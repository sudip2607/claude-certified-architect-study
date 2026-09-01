# 1. Agentic Loop Fundamentals

**Duration:** 2-3 hours  
**Difficulty:** Foundational  
**Status:** Core concept — master before moving forward

---

## Overview

The **agentic loop** is the heartbeat of Claude-powered applications. It's a simple but critical pattern that enables Claude to use tools, reason about results, and make decisions autonomously.

**Why this matters:** 27% of the exam tests agentic loop concepts. Weak understanding here = weak overall score.

---

## The 5-Step Loop (Commit to Memory)

This is THE most important concept. Learn it by heart.

```
┌─────────────────────────────────────┐
│   Step 1: Send Request to Model     │
│  (Include conversation history,     │
│   available tools, system prompt)   │
└─────────────────┬───────────────────┘
                  │
                  ▼
┌─────────────────────────────────────┐
│   Step 2: Check stop_reason         │
│  (The KEY decision point)           │
└──────┬──────────────────┬───────────┘
       │                  │
   "end_turn"        "tool_use"
       │                  │
       ▼                  ▼
    Step 6:         Step 3 & 4:
   Done.            Execute Tools &
  Return to         Collect Results
  User                  │
                        │
                   Step 5:
                 Append Results
                 to Context
                        │
                        ├─→ Loop back to Step 2
```

### Step 1: Send Request to Model

```python
response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=2048,
    system="You are a helpful assistant.",
    tools=[...],                          # Available tools
    messages=[...]                        # Conversation history
)
```

**Key point:** Include ALL relevant context:
- Current task
- Conversation history
- Available tools with clear descriptions
- User input

### Step 2: Check stop_reason (CRITICAL!)

```python
if response.stop_reason == "end_turn":
    # Model is done. Return response to user.
    return response.content
    
elif response.stop_reason == "tool_use":
    # Model chose to use a tool. Continue loop.
    # Go to Step 3
    pass

else:
    # Unexpected stop reason. Handle gracefully.
    raise Exception(f"Unexpected stop: {response.stop_reason}")
```

**Why this matters:** `stop_reason` is the ONLY reliable signal. Parsing prose ("I'll use tool X") is fragile and unreliable.

### Step 3 & 4: Execute Tools & Collect Results

```python
tool_results = []

for content_block in response.content:
    if content_block.type == "tool_use":
        tool_name = content_block.name
        tool_input = content_block.input
        tool_use_id = content_block.id
        
        # Execute the tool (your implementation)
        result = execute_tool(tool_name, tool_input)
        
        # Collect the result
        tool_results.append({
            "type": "tool_result",
            "tool_use_id": tool_use_id,
            "content": str(result)
        })
```

**Key point:** Each tool result must include:
- `type: "tool_result"` (exact string)
- `tool_use_id` (matches the request)
- `content` (the actual result)

### Step 5: Append to Context & Loop

```python
# Add assistant's response (with tool calls)
messages.append({
    "role": "assistant",
    "content": response.content
})

# Add tool results
messages.append({
    "role": "user",
    "content": tool_results
})

# Loop back to Step 2
# (In real code: loop while True, call API again)
```

**Key point:** Tool results MUST be appended to context. Without this, the model can't reason about what happened.

### Step 6: End

When `stop_reason == "end_turn"`:
```python
# Extract the final response
final_response = [block for block in response.content 
                  if hasattr(block, 'text')]
return final_response
```

---

## Real Example: Customer Support Agent

Let's walk through a real interaction showing all 5 steps:

### Initial Prompt (User Input)
```
User: "I need to return my order. My email is john@example.com"
```

### Step 1: Send Request
```python
messages = [
    {
        "role": "user",
        "content": "I need to return my order. My email is john@example.com"
    }
]

response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=1024,
    tools=[
        {
            "name": "lookup_customer",
            "description": "Find customer by email. Returns: ID, name, status.",
            "input_schema": {
                "type": "object",
                "properties": {
                    "email": {"type": "string"}
                },
                "required": ["email"]
            }
        },
        {
            "name": "list_orders",
            "description": "List customer orders. Returns: order list with dates, amounts, status.",
            "input_schema": {
                "type": "object",
                "properties": {
                    "customer_id": {"type": "string"}
                },
                "required": ["customer_id"]
            }
        }
    ],
    messages=messages
)
```

### Step 2: Check stop_reason
```python
print(f"Stop reason: {response.stop_reason}")
# Output: Stop reason: tool_use

# Model chose to use a tool, so continue loop
```

### Step 3 & 4: Execute & Collect Results
```python
# Model response includes:
# {
#   "type": "tool_use",
#   "id": "toolu_123",
#   "name": "lookup_customer",
#   "input": {"email": "john@example.com"}
# }

tool_results = []

for block in response.content:
    if block.type == "tool_use":
        # Execute: lookup_customer with email
        result = database.find_customer(email="john@example.com")
        # Returns: {"id": "CUST_123", "name": "John Doe", "status": "active"}
        
        tool_results.append({
            "type": "tool_result",
            "tool_use_id": block.id,
            "content": json.dumps(result)
        })
```

### Step 5: Append & Loop
```python
# Add assistant's tool use request
messages.append({
    "role": "assistant",
    "content": response.content
})

# Add tool results
messages.append({
    "role": "user",
    "content": tool_results
})

# Now call API again with updated messages
response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=1024,
    tools=[...],  # Same tools
    messages=messages  # Now includes: original request + tool call + tool result
)

# Check stop_reason again
print(f"Stop reason: {response.stop_reason}")
# Output: Stop reason: tool_use
# (Model wants to call list_orders next)
```

### Loop Again (Call list_orders)
```python
# Same flow: check stop_reason, execute tool, collect result, append to messages
# ...after this loop iteration...

# Now model has: customer ID + customer details
# Model calls: list_orders with customer ID
# Tool returns: list of orders

# Append result to messages, loop again
# ...

# Eventually model is satisfied and returns:
# stop_reason: "end_turn"
# Response text: "I found your account! You have 3 orders. Which one would you like to return?"
```

---

## Critical Distinctions

### ❌ WRONG: Parsing Prose
```python
# DO NOT DO THIS
response_text = str(response.content)
if "lookup_customer" in response_text:
    # Call lookup_customer
```

**Why it's wrong:** Prose parsing is fragile. Model might say "I could use..." or "Let me try..." or phrase it differently. You can't reliably parse it.

### ✅ CORRECT: Use stop_reason
```python
# DO THIS
if response.stop_reason == "tool_use":
    # Call the tool. Model explicitly requested it.
```

**Why it's right:** `stop_reason` is a machine-readable signal. It's always correct.

---

### ❌ WRONG: One API Call
```python
response = client.messages.create(...)
# Assume model did everything in one shot
return response.content  # Wrong! Tool results never added to context
```

**Why it's wrong:** Model needs to see tool results to reason about them.

### ✅ CORRECT: Loop Until end_turn
```python
while True:
    response = client.messages.create(...)
    
    if response.stop_reason == "end_turn":
        return response.content
    
    if response.stop_reason == "tool_use":
        # Execute tool
        # Append result to messages
        # Loop again with UPDATED context
```

**Why it's right:** Each loop iteration adds new information to the context.

---

## Tool Choice Modes

The `tool_choice` parameter controls how aggressive tool use is:

### `tool_choice: "auto"` (Default)
- Model can respond with text OR call a tool
- Default for general-purpose agents when an action is not guaranteed
- Allows the model to ask a clarifying question instead of inventing tool parameters

**When to use:** Any turn where plain text may be the appropriate next step.

```python
response = client.messages.create(
    ...,
    tool_choice="auto"  # Might return text instead of calling tool
)
```

### `tool_choice: "any"`
- Model MUST call some tool (not text response)
- The model may choose which available tool to call
- Use only when the turn structurally requires an action

**When to use:** A pipeline step that must perform a lookup but needs to choose the correct lookup tool.

```python
response = client.messages.create(
    ...,
    tool_choice="any"  # Must call a tool
)
```

### Named `tool_choice` (Forced)
- Model MUST call specific tool
- Useful for critical operations

**When to use:** Producing one specific schema-shaped output. A named tool constrains response shape; it does not make an irreversible action safe. High-risk actions still require a permission boundary or `PreToolUse` gate.

```python
response = client.messages.create(
    ...,
    tool_choice={
        "type": "tool",
        "name": "escalate_to_human"
    }  # Must call escalate_to_human
)
```

---

## Error Handling in the Loop

### Scenario 1: Tool Execution Fails
```python
for block in response.content:
    if block.type == "tool_use":
        try:
            result = execute_tool(block.name, block.input)
        except ToolNotFound:
            result = {
                "isError": True,
                "errorCategory": "tool_not_found",
                "message": f"Tool {block.name} not found"
            }
        except ValidationError as e:
            result = {
                "isError": True,
                "errorCategory": "invalid_input",
                "message": f"Invalid input: {e}",
                "isRetryable": True
            }
        
        tool_results.append({
            "type": "tool_result",
            "tool_use_id": block.id,
            "content": json.dumps(result)
        })

# Append result and loop
# Model will see the error and decide what to do
```

### Scenario 2: Retry Logic
```python
max_iterations = 10
iteration = 0

while iteration < max_iterations:
    response = client.messages.create(...)
    
    if response.stop_reason == "end_turn":
        return response.content
    
    if response.stop_reason == "tool_use":
        # Execute and loop
        iteration += 1
    else:
        # Unexpected stop reason
        raise Exception(f"Unexpected: {response.stop_reason}")

# If we get here, max iterations reached
raise Exception("Agent exceeded maximum iterations")
```

---

## Decision Tree: When to Loop vs When to Stop

```
Is stop_reason == "end_turn"?
├─ YES → Return response (model is done)
└─ NO → Is stop_reason == "tool_use"?
         ├─ YES → Execute tool, append result, loop
         └─ NO → Handle unexpected stop reason
```

---

## Common Mistakes

### Mistake 1: Not Including Tool Descriptions
```python
# WRONG
tools = [
    {
        "name": "lookup_customer",
        "input_schema": {...}  # No description!
    }
]

# Model has no idea when to use this tool
```

**Fix:** Always include clear descriptions:
```python
tools = [
    {
        "name": "lookup_customer",
        "description": "Find a customer by email or ID. Returns name, status, account age.",
        "input_schema": {...}
    }
]
```

### Mistake 2: Not Checking stop_reason
```python
# WRONG
response = client.messages.create(...)
# Assume it worked, extract response
print(response.content[0].text)

# But if stop_reason was "tool_use", there's no text!
```

**Fix:** Always check stop_reason first:
```python
if response.stop_reason == "end_turn":
    print(response.content[0].text)  # Safe now
```

### Mistake 3: Forgetting Tool Results
```python
# WRONG
messages.append({
    "role": "assistant",
    "content": response.content
})
# Forgot to append tool results!
# Next call will fail

# Model doesn't know what the tool returned
```

**Fix:** Always append both:
```python
messages.append({"role": "assistant", "content": response.content})
messages.append({"role": "user", "content": tool_results})
```

### Mistake 4: Using tool_choice: "auto"
```python
# WRONG for agents
response = client.messages.create(
    ...,
    tool_choice="auto"
)

# Model might return text instead of calling a tool
# Forward progress is unreliable
```

**Fix:** Use "any" for agents:
```python
response = client.messages.create(
    ...,
    tool_choice="any"
)
```

---

## Flashcard Prompts (Memorize These)

**Q1: The model returns stop_reason = 'tool_use'. What do you do?**
A: Execute the tool(s), collect results, append to messages context, call API again.

**Q2: When should you parse prose to find which tool was called?**
A: Never. Use stop_reason field instead. Prose parsing is unreliable.

**Q3: Why must tool results be appended to the message context?**
A: So the model can reason about what the tool returned and decide next steps.

**Q4: What's the difference between tool_choice: "auto" and "any"?**
A: "auto" = model can respond with text OR call tool. "any" = model MUST call a tool.

**Q5: How many API calls are usually needed in an agentic loop?**
A: At least 2. First to request, second to receive tool call. Usually 3+ for complex tasks.

**Q6: What indicates the agent is done?**
A: stop_reason == "end_turn"

---

## Implementation Checklist

When building your first agent, verify:

- [ ] Tool descriptions are clear and specific
- [ ] You check `stop_reason`, not parse prose
- [ ] Tool results are appended to messages BEFORE next API call
- [ ] You handle both "end_turn" and "tool_use" cases
- [ ] Tool results include: type, tool_use_id, content
- [ ] You have a loop iteration limit to prevent infinite loops
- [ ] Error responses are structured (isError, errorCategory, message)
- [ ] You tested at least 3 scenarios (success, error, unexpected)

---

## Next: Exercise

Now that you understand the loop conceptually, go to:

📂 **[/exercises/01-agentic-loop/README.md](../../exercises/01-agentic-loop/README.md)**

Implement a working agent with:
- 2 tools (lookup_customer, escalate_to_human)
- Full 5-step loop
- 3 test scenarios
- Clear comments on each step

**Estimated time:** 2-3 hours

---

**Mastery Check:** Can you explain the 5-step loop WITHOUT this guide? If yes, move to next topic.

---

*Next topic: [2-multi-agent-systems.md](./02-multi-agent-systems.md)*
