# 2. Multi-Agent Systems & Delegation

**Duration:** 2-3 hours  
**Prerequisite:** Read 01-agentic-loop-fundamentals.md first  
**Difficulty:** Intermediate

---

## Overview

Single agents are powerful. **Multi-agent systems are transformative.**

A multi-agent system combines multiple specialized agents:
- **Coordinator agent** → Understands user intent, breaks down task, delegates
- **Specialized subagents** → Deep experts in narrow domains (research, analysis, validation)
- **Structured handoffs** → Clear data format between agents
- **Hierarchical control** → Coordinator orchestrates everything

---

## Why Multi-Agent Systems Matter

### Single Agent Limitations
```
User: "Research AI trends and write analysis"
    ↓
Single Agent: "I'll search, read, synthesize, and write"
    ↓
Problem: Agent context window fills up
         - Search results take tokens
         - Analysis takes tokens
         - Writing takes tokens
         - Context runs out
```

### Multi-Agent Solution
```
User: "Research AI trends and write analysis"
    ↓
Coordinator: "I'll delegate search and analysis to specialists"
    ├→ Search Subagent: "Find 5 key papers, summarize findings"
    └→ Analysis Subagent: "Receive findings, write report"
    ↓
Result: Each agent fresh context, specialized focus, better output
```

---

## Architecture: Coordinator + Subagents

```
┌─────────────────────────────────────────┐
│         User Request                    │
└────────────────────┬────────────────────┘
                     │
                     ▼
    ┌────────────────────────────────┐
    │   COORDINATOR AGENT            │
    │                                │
    │ 1. Understand intent           │
    │ 2. Break into subagent tasks   │
    │ 3. Call subagents              │
    │ 4. Aggregate results           │
    │ 5. Respond to user             │
    └────────────┬─────────────┬──────┘
                 │             │
        ┌────────▼──┐    ┌─────▼────────┐
        │ SUBAGENT 1│    │ SUBAGENT 2   │
        │ (Search)  │    │ (Analysis)   │
        │           │    │              │
        │ Focused   │    │ Focused      │
        │ task only │    │ task only    │
        └───────────┘    └──────────────┘
                 │             │
                 └────────┬────┘
                          │
            ┌─────────────▼──────────────┐
            │  Coordinator receives      │
            │  results from both         │
            │  Aggregates & responds     │
            └────────────────────────────┘
```

---

## Critical Principle: Explicit Context Passing

### ❌ WRONG: Assuming Subagent Inherits Context
```python
# Coordinator agent found customer details
coordinator_findings = {
    "customer_id": "CUST_123",
    "email": "john@example.com",
    "status": "active"
}

# Then calls subagent:
subagent_response = call_subagent(
    task="Analyze refund policy for this customer"
    # FORGOT to pass coordinator_findings!
)

# Subagent doesn't know customer details
# Must look them up again (inefficient)
# Or fails completely
```

### ✅ CORRECT: Explicit Context Passing
```python
# Coordinator found customer details
coordinator_findings = {
    "customer_id": "CUST_123",
    "email": "john@example.com",
    "status": "active",
    "account_age_days": 365
}

# Coordinator calls subagent WITH context:
subagent_task = f"""
You are a refund policy specialist.

Customer details (from coordinator):
- ID: {coordinator_findings['customer_id']}
- Email: {coordinator_findings['email']}
- Account age: {coordinator_findings['account_age_days']} days
- Status: {coordinator_findings['status']}

Task: Determine if this customer is eligible for a refund.
Return: JSON with eligible: true/false, reason, max_refund_amount
"""

subagent_response = call_subagent(task=subagent_task)

# Subagent has all needed context, can answer immediately
```

**Key principle:** Subagents do NOT inherit parent context. You must pass it explicitly.

---

## Implementation: Coordinator Agent

```python
class CoordinatorAgent:
    def __init__(self):
        self.client = Anthropic()
    
    def run(self, user_request: str) -> str:
        """Main coordinator loop."""
        
        # Step 1: Understand the request
        analysis = self._analyze_request(user_request)
        # Returns: {
        #   "intent": "customer_support",
        #   "subagent_tasks": [
        #     {"name": "search", "goal": "Find customer details"},
        #     {"name": "policy", "goal": "Check refund policy"}
        #   ]
        # }
        
        # Step 2: Call subagents in parallel (or sequence)
        subagent_results = {}
        
        for subtask in analysis["subagent_tasks"]:
            result = self._delegate_to_subagent(
                agent_type=subtask["name"],
                goal=subtask["goal"],
                context={
                    "user_request": user_request,
                    "prior_findings": subagent_results
                }
            )
            subagent_results[subtask["name"]] = result
        
        # Step 3: Aggregate results
        final_response = self._synthesize_response(
            user_request=user_request,
            subagent_results=subagent_results
        )
        
        return final_response
    
    def _delegate_to_subagent(self, agent_type: str, goal: str, context: dict) -> dict:
        """Call a specialized subagent."""
        
        # Build explicit task prompt WITH context
        task_prompt = f"""
You are a specialized {agent_type} agent.

CONTEXT (from coordinator):
{json.dumps(context, indent=2)}

GOAL:
{goal}

INSTRUCTIONS:
1. Use ONLY the provided context
2. Don't re-lookup information
3. Return JSON with: findings, confidence, errors (if any)

OUTPUT FORMAT:
{{
    "findings": "what you found",
    "confidence": 0.95,
    "sources": ["source1", "source2"],
    "errors": []
}}
"""
        
        # Call subagent with explicit context
        messages = [{"role": "user", "content": task_prompt}]
        
        response = self.client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            messages=messages
        )
        
        # Extract and return results
        result_text = response.content[0].text
        return json.loads(result_text)
```

---

## Implementation: Subagent

```python
class SpecializedSubagent:
    def __init__(self, agent_type: str):
        self.client = Anthropic()
        self.agent_type = agent_type
    
    def run(self, task_prompt: str) -> dict:
        """Execute a specific task using coordinator context."""
        
        messages = [{"role": "user", "content": task_prompt}]
        
        response = self.client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            messages=messages
        )
        
        # Parse response to JSON
        result_text = response.content[0].text
        
        try:
            result = json.loads(result_text)
            return result
        except json.JSONDecodeError:
            return {
                "findings": result_text,
                "confidence": 0.5,
                "errors": ["Could not parse JSON"]
            }
```

---

## Real Example: Customer Support Research Flow

**User:** "I need help with order ABC123. Check refund policy and let me know my options."

### Coordinator Breakdown
```
Intent: Customer support / refund inquiry

Subagents needed:
1. Search Agent: "Find order ABC123, get status & amount"
2. Policy Agent: "Check refund policy for $150 order"
3. Summary Agent: "Synthesize findings + policy + options"
```

### Coordinator Call 1: Search Subagent
```python
search_task = """
You are a customer search specialist.

CONTEXT:
- Order ID: ABC123
- User is asking about: Refund options

GOAL:
Find this order and return its details.

OUTPUT JSON:
{
    "order_id": "ABC123",
    "amount": 150.00,
    "date": "2024-01-15",
    "status": "delivered",
    "confidence": 0.95
}
"""

search_result = search_subagent.run(search_task)
# Returns: {"order_id": "ABC123", "amount": 150.00, ...}
```

### Coordinator Call 2: Policy Subagent
```python
policy_task = f"""
You are a refund policy specialist.

CONTEXT (from coordinator):
- Order ID: {search_result['order_id']}
- Amount: ${search_result['amount']}
- Order date: {search_result['date']}
- Days since order: {(datetime.now() - parse_date(search_result['date'])).days}

GOAL:
Determine refund eligibility per company policy.

POLICY RULES:
- Full refund within 30 days
- Partial refund (50%) 31-60 days
- No refund after 60 days

OUTPUT JSON:
{
    "eligible": true/false,
    "refund_amount": 150.00,
    "policy_rule": "Full refund within 30 days",
    "confidence": 0.99
}
"""

policy_result = policy_subagent.run(policy_task)
# Returns: {"eligible": true, "refund_amount": 150.00, ...}
```

### Coordinator Synthesizes
```python
final_response = coordinator.synthesize(
    user_request="Help with order ABC123 refund",
    search_result=search_result,
    policy_result=policy_result
)

# Outputs: "Your $150 order from Jan 15 is eligible for full refund
#          under our 30-day return policy. Would you like to proceed?"
```

---

## Parallel vs Sequential Subagents

### Sequential (One After Another)
```python
# Call subagent 1
result1 = call_subagent("search", "Find customer")
# Wait for result...

# Call subagent 2 (using result1)
result2 = call_subagent("policy", "Check policy", context=result1)
# Wait for result...

# Total time: ~4 seconds (2 sec + 2 sec)
```

**When to use:** Later subagent needs earlier results

### Parallel (Simultaneously)
```python
# Call both at same time
import asyncio

async def parallel_calls():
    search_task = call_subagent_async("search", "Find customer")
    analysis_task = call_subagent_async("analysis", "Analyze options")
    
    result1, result2 = await asyncio.gather(search_task, analysis_task)
    return result1, result2

# Total time: ~2 seconds (both run in parallel)
```

**When to use:** Subagents are independent (no dependency between them)

---

## Handoff Format: Structured Data

When passing data between coordinator and subagents, use consistent format:

```json
{
    "case_id": "CUST_123_2024",
    "customer_id": "CUST_123",
    "order_id": "ORD_456",
    "timestamp": "2024-01-15T10:30:00Z",
    
    "issue": {
        "type": "refund",
        "description": "Customer wants to return order",
        "priority": "normal"
    },
    
    "findings": {
        "order_amount": 150.00,
        "order_date": "2024-01-15",
        "days_since_order": 5,
        "eligibility": true
    },
    
    "next_action": {
        "type": "process_refund",
        "steps": [
            "Verify customer identity",
            "Process $150 refund",
            "Send confirmation email"
        ]
    }
}
```

**Why structured data?** 
- Easy to pass between agents
- Each agent knows what to expect
- Error handling is consistent
- Handoffs are clear

---

## Error Handling: Subagent Failures

### If Subagent Fails
```python
try:
    result = call_subagent(task)
except SubagentError as e:
    # Handle gracefully
    result = {
        "error": True,
        "error_message": str(e),
        "partial_findings": None,
        "recommended_action": "escalate_to_human"
    }
    
    # Coordinator decides what to do
    if result.get("recommended_action") == "escalate_to_human":
        return coordinator.escalate(result)
```

### Return Structured Errors
```python
# Subagent returns:
{
    "error": True,
    "error_category": "not_found",
    "message": "Order ABC123 not found",
    "isRetryable": False,
    "suggested_action": "Ask user for valid order ID"
}

# Coordinator processes error, maybe asks user for clarification
```

---

## Common Mistakes

### Mistake 1: Assuming Subagent Context
```python
# WRONG
coordinator_findings = {"customer_id": "CUST_123", ...}

subagent_response = call_subagent(
    "Check refund status"  # Subagent doesn't know customer_id!
)
```

**Fix:** Pass context explicitly in prompt

### Mistake 2: Overloading Subagent Task
```python
# WRONG
subagent_task = """
1. Find the customer
2. Look up all their orders
3. Check refund policy
4. Calculate tax implications
5. Generate invoice
6. Process refund
7. Send confirmation
"""
# Subagent is now a super-agent, defeats purpose
```

**Fix:** Give subagent ONE narrow responsibility

### Mistake 3: Not Aggregating Results
```python
# WRONG
search_result = call_search_subagent(...)
policy_result = call_policy_subagent(...)
# Then just return policy_result to user
# Threw away search_result!
```

**Fix:** Coordinator aggregates all results before responding

### Mistake 4: Calling Subagent With No Context
```python
# WRONG
call_subagent("Analyze customer")
# No context! Subagent doesn't know which customer
```

**Fix:** Include required context in task prompt

---

## Decision Tree: When to Use Subagents

```
Is the task complex/multi-faceted?
├─ NO → Single agent is fine
└─ YES → Need subagents?
         ├─ YES, multiple independent tasks → Parallel subagents
         ├─ YES, sequential dependencies → Sequential subagents
         └─ NO → Maybe just one agent with clear tools
```

---

## Flashcard Prompts

**Q1: Subagent needs parent context. How do you pass it?**
A: Explicitly include it in the task prompt. Subagents do NOT inherit parent context automatically.

**Q2: When should you call subagents in parallel?**
A: When they are independent (no dependencies between them).

**Q3: What's a structured handoff format?**
A: A consistent JSON/dict structure that passes data between coordinator and subagents. Includes: case_id, findings, next_action, etc.

**Q4: What should a subagent return if it fails?**
A: Structured error with: error flag, error_category, message, isRetryable, suggested_action.

---

## Implementation Checklist

- [ ] Coordinator breaks task into subagent tasks
- [ ] Each subagent has ONE clear responsibility
- [ ] Context explicitly passed in task prompt
- [ ] Handoff format is consistent JSON/dict
- [ ] Errors are structured, not prose
- [ ] Results are aggregated before final response
- [ ] Tested with 3+ scenarios

---

## Next: Exercise

📂 **[/exercises/02-multi-agent-systems/README.md](../../exercises/02-multi-agent-systems/README.md)**

Build a research workflow:
- Coordinator: Breaks down research question
- Search Subagent: Finds sources
- Synthesis Subagent: Writes report using coordinator's findings

**Estimated time:** 3-4 hours

---

*Next topic: [3-decision-trees.md](./03-decision-trees.md)*
