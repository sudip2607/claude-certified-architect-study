# Exercise: Agentic Loop Fundamentals

**Domain:** 1 (Agentic Architecture)  
**Time:** 4-6 hours  
**Status:** 📋 Not Started  
**Difficulty:** Foundational (Required before advanced)

## Objective

Implement a working agentic loop that handles:
- ✅ Tool selection and execution
- ✅ Stop reason checking
- ✅ Context accumulation
- ✅ Error recovery
- ✅ Required tool turns using `tool_choice="any"` when the workflow must act
- ✅ Safe failure handling with structured errors and a loop limit

## What You'll Build

A customer support agent with **2 tools**:
1. `lookup_customer` — Verify customer by ID or email
2. `escalate_to_human` — Create support ticket for human review

**Agent behavior:**
- Takes user questions about orders/billing
- Looks up customer info
- Routes to human if issue is complex

## Success Criteria

- [ ] Agent implements the 5-step loop
- [ ] Correctly checks `stop_reason` field (not parsing prose)
- [ ] Tool results are appended to context
- [ ] At least 1 retry scenario works (tool error → recovery)
- [ ] Tool calls are forced correctly when a tool action is required (`tool_choice="any"`)
- [ ] Loop includes a maximum turn count to prevent infinite loops
- [ ] Errors are structured (`isError`, `errorCategory`, `message`) instead of vague strings
- [ ] Code is documented with step numbers

## Starter Template

Choose your language:

### Python
```python
from anthropic import Anthropic

def run_agent_loop():
    """Agentic loop: request → tool → result → loop."""
    client = Anthropic()
    
    tools = [
        {
            "name": "lookup_customer",
            "description": "Find customer by ID or email. Returns: ID, name, email, status.",
            "input_schema": {
                "type": "object",
                "properties": {
                    "customer_id": {"type": "string"},
                    "email": {"type": "string"}
                }
            }
        },
        {
            "name": "escalate_to_human",
            "description": "Create support ticket for human review.",
            "input_schema": {
                "type": "object",
                "properties": {
                    "customer_id": {"type": "string"},
                    "issue": {"type": "string"}
                }
            }
        }
    ]
    
    messages = []
    user_input = "I need help with my order. My email is john@example.com"
    messages.append({"role": "user", "content": user_input})
    
    max_turns = 6
    turn_count = 0

    while True:
        turn_count += 1
        if turn_count > max_turns:
            print("Loop limit reached; exiting safely.")
            break

        # Step 1: Send request to model
        response = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            tools=tools,
            tool_choice="any",
            messages=messages
        )
        
        # Step 2: Check stop_reason
        if response.stop_reason == "end_turn":
            # Step 6: Agent done
            print("Agent response:", response.content)
            break
        
        if response.stop_reason != "tool_use":
            # Unexpected stop reason
            print(f"Unexpected stop reason: {response.stop_reason}")
            break
        
        # Step 3: Execute requested tool(s)
        tool_results = []
        for content_block in response.content:
            if content_block.type == "tool_use":
                tool_name = content_block.name
                tool_input = content_block.input
                tool_use_id = content_block.id
                
                # Execute tool (mock implementation)
                if tool_name == "lookup_customer":
                    result = f"Found customer: John Doe (ID: {tool_input.get('customer_id', 'N/A')})"
                elif tool_name == "escalate_to_human":
                    result = f"Ticket created for {tool_input.get('issue', 'unknown issue')}"
                else:
                    result = "Tool not found"
                
                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": tool_use_id,
                    "content": result
                })
        
        # Step 4: Append tool results to context
        messages.append({"role": "assistant", "content": response.content})
        messages.append({"role": "user", "content": tool_results})
        
        # Step 5: Loop back to step 1

if __name__ == "__main__":
    run_agent_loop()
```

### JavaScript/TypeScript
```typescript
import Anthropic from "@anthropic-ai/sdk";

async function runAgentLoop() {
  const client = new Anthropic();
  
  const tools: Anthropic.Tool[] = [
    {
      name: "lookup_customer",
      description: "Find customer by ID or email",
      input_schema: {
        type: "object" as const,
        properties: {
          customer_id: { type: "string" },
          email: { type: "string" }
        }
      }
    },
    {
      name: "escalate_to_human",
      description: "Create support ticket",
      input_schema: {
        type: "object" as const,
        properties: {
          customer_id: { type: "string" },
          issue: { type: "string" }
        }
      }
    }
  ];
  
  let messages: Anthropic.MessageParam[] = [
    { role: "user", content: "I need help with my order. My email is john@example.com" }
  ];
  
  while (true) {
    // Step 1: Send request
    const response = await client.messages.create({
      model: "claude-3-5-sonnet-20241022",
      max_tokens: 1024,
      tools,
      messages
    });
    
    // Step 2: Check stop_reason
    if (response.stop_reason === "end_turn") {
      console.log("Agent response:", response.content);
      break;
    }
    
    if (response.stop_reason !== "tool_use") {
      console.log("Unexpected stop:", response.stop_reason);
      break;
    }
    
    // Step 3: Execute tools
    const toolResults: Anthropic.ToolResultBlockParam[] = [];
    for (const block of response.content) {
      if (block.type === "tool_use") {
        let result = "Tool executed";
        if (block.name === "lookup_customer") {
          result = `Found: John Doe`;
        }
        
        toolResults.push({
          type: "tool_result",
          tool_use_id: block.id,
          content: result
        });
      }
    }
    
    // Step 4: Append results
    messages.push({ role: "assistant", content: response.content });
    messages.push({ role: "user", content: toolResults });
  }
}

runAgentLoop();
```

## Test Scenarios

### Scenario 1: Successful Lookup
**Input:** "I need help. My email is john@example.com"  
**Expected:** Agent calls `lookup_customer`, gets result, responds to user

### Scenario 2: Escalation Path
**Input:** "I was overcharged and need a refund immediately"  
**Expected:** Agent recognizes complexity, calls `escalate_to_human`

### Scenario 3: Error Recovery
**Input:** "Look up customer 999999" (invalid ID)  
**Expected:** Tool returns error; agent asks for clarification or escalates

## Submission Checklist

- [ ] Code implements the 5-step loop explicitly
- [ ] Each step is labeled (Step 1, Step 2, etc.)
- [ ] `stop_reason` is checked, not prose parsing
- [ ] Tool results are correctly appended to messages
- [ ] When a tool action is required, the agent uses `tool_choice="any"`
- [ ] Loop has a turn cap and structured error handling
- [ ] At least 3 test scenarios pass
- [ ] Commit message: "Exercise 1: Agentic loop fundamentals"
- [ ] No errors on clean run

## Mark Complete

Once all scenarios pass:
```bash
touch .completed
git add .
git commit -m "Exercise 1: Agentic loop fundamentals complete"
```

---

**Next Concept:** Multi-agent systems in the domain guide

Progress auto-detected from `.completed` file.
