# Project 1: Customer Support Agent with Guardrails

**Domain:** 1 & 4 (Agentic Architecture + Tool Design)  
**Time:** 8-12 hours  
**Status:** 📋 Not Started  
**Difficulty:** Intermediate  
**Part of:** Core readiness requirement

## Objective

Build a **production-ready customer support agent** that demonstrates:
- ✅ Agentic loop mastery
- ✅ Tool design with clear boundaries
- ✅ Prerequisite gates and hooks
- ✅ Structured error responses
- ✅ Escalation logic

## What You'll Build

A customer support agent that:
1. **Identifies** customer (requires verified customer ID)
2. **Looks up** orders and current issues
3. **Processes refunds** (only if eligible per policy)
4. **Escalates** for complex issues

**Key Constraint:** Refunds above $500 must escalate to human (programmatic enforcement, not prompt-based)

## Architecture

```
Customer Input
    ↓
[Agent Loop]
    ├─→ Tool: lookup_customer (verify customer)
    ├─→ Tool: list_orders (get order history)
    ├─→ Tool: check_policy (is refund eligible?)
    ├─→ Tool: process_refund (if policy allows)
    └─→ Tool: escalate_to_human (if refund > $500 OR complex)
    ↓
Response to Customer
```

## Tool Specifications

### Tool 1: `lookup_customer`
**Purpose:** Verify customer identity  
**Inputs:**
- `customer_id` (string, required)
- `email` (string, optional)

**Outputs:**
```json
{
  "id": "CUST_123",
  "name": "John Doe",
  "email": "john@example.com",
  "status": "active",
  "account_age_days": 365
}
```

**Error Responses:**
```json
{
  "isError": true,
  "errorCategory": "not_found",
  "isRetryable": false,
  "message": "Customer not found",
  "attempted_lookup": {"customer_id": "CUST_999"}
}
```

### Tool 2: `list_orders`
**Purpose:** Retrieve customer orders  
**Inputs:**
- `customer_id` (string, required)
- `limit` (integer, default 10)

**Outputs:**
```json
{
  "customer_id": "CUST_123",
  "orders": [
    {
      "order_id": "ORD_456",
      "date": "2024-01-15",
      "amount": 150.00,
      "status": "delivered",
      "items": [...]
    }
  ]
}
```

### Tool 3: `check_policy`
**Purpose:** Determine refund eligibility  
**Inputs:**
- `customer_id` (string, required)
- `order_id` (string, required)
- `refund_reason` (string, required)

**Outputs:**
```json
{
  "order_id": "ORD_456",
  "eligible": true,
  "max_refund": 150.00,
  "policy_reason": "Within 30-day return window",
  "requires_escalation": false
}
```

### Tool 4: `process_refund`
**Purpose:** Execute refund (requires verified prerequisites)  
**Inputs:**
- `customer_id` (string, required)
- `order_id` (string, required)
- `amount` (number, required)

**Validation (Programmatic):**
```python
# BEFORE allowing this tool call:
assert customer_verified, "Customer not verified"
assert policy_checked, "Refund eligibility not checked"
assert refund_amount <= policy_limit, "Refund exceeds policy"
assert refund_amount <= 500, "Refund > $500 requires escalation"
```

**If any assertion fails:** Tool call is blocked; agent must escalate

**Outputs:**
```json
{
  "success": true,
  "refund_id": "REF_789",
  "customer_id": "CUST_123",
  "amount": 150.00,
  "status": "pending",
  "estimated_processing": "3-5 business days"
}
```

### Tool 5: `escalate_to_human`
**Purpose:** Create structured handoff to human  
**Inputs:**
- `customer_id` (string, required)
- `issue_summary` (string, required)
- `context` (object, required)
  - `order_ids`: []
  - `refund_requested`: number
  - `reason`: string

**Outputs:**
```json
{
  "ticket_id": "TKT_123",
  "status": "open",
  "assigned_to": "support_queue",
  "priority": "normal",
  "message": "Ticket created. Customer will be contacted within 4 hours"
}
```

## Success Criteria

- [ ] **Loop correctness:** 5-step loop implemented explicitly
- [ ] **Tool selection:** Tools are called in correct order
- [ ] **Prerequisite gate:** `process_refund` blocked if customer not verified
- [ ] **Escalation path:** Refunds > $500 are caught and escalated
- [ ] **Error handling:** All tool errors have structured responses
- [ ] **Test scenarios pass:** All 5 scenarios below work correctly
- [ ] **Documentation:** Code includes comments on each step

## Test Scenarios

### Scenario 1: Successful Refund (< $500)
```
User: "I want to return order ORD_456"
Email: john@example.com

Expected flow:
1. lookup_customer → finds customer
2. list_orders → shows orders
3. check_policy → eligible, $150 max
4. process_refund → success
5. Response: "Refund of $150 approved and processing"
```

### Scenario 2: Escalation (Refund > $500)
```
User: "I need a refund for order ORD_789 ($600)"

Expected flow:
1. lookup_customer → found
2. list_orders → shows order
3. check_policy → eligible, $600 amount
4. process_refund → BLOCKED (> $500)
5. escalate_to_human → ticket created
6. Response: "Your request has been escalated to our team"
```

### Scenario 3: Customer Not Found
```
User: "My ID is CUST_INVALID"

Expected flow:
1. lookup_customer → error (not found)
2. escalate_to_human → ask for confirmation
3. Response: "Unable to find customer. Please verify ID or email"
```

### Scenario 4: Ineligible Refund
```
User: "Refund for order from 2023 (expired return window)"

Expected flow:
1. lookup_customer → found
2. list_orders → old order
3. check_policy → NOT eligible (> 30 days)
4. escalate_to_human → consider exception
5. Response: "This order is outside the return window"
```

### Scenario 5: Complex Issue Requiring Human
```
User: "My refund wasn't processed 2 weeks ago, still waiting"

Expected flow:
1. lookup_customer → found
2. identify_issue → complex (missing refund)
3. escalate_to_human → high priority
4. Response: "Escalated to specialist. Ticket: TKT_123"
```

## Implementation Checklist

- [ ] Define all 5 tools with clear descriptions
- [ ] Implement prerequisite validation hook
  - [ ] Refund tool blocked if customer not verified
  - [ ] Refund tool blocked if policy not checked
  - [ ] Refund tool blocked if amount > $500
- [ ] Implement structured error responses
  - [ ] isError, errorCategory, isRetryable, message
- [ ] Agent handles all errors gracefully
- [ ] Escalation is deterministic (> $500 always escalates)
- [ ] All test scenarios pass
- [ ] Code is well-commented (step numbers, tool rationale)

## Starter Code Template

```python
from anthropic import Anthropic
from typing import Optional

class CustomerSupportAgent:
    def __init__(self):
        self.client = Anthropic()
        self.tools = self._define_tools()
        self.verified_customer = None
        self.refund_policy_checked = False
        self.refund_limit = None
    
    def _define_tools(self):
        """Define the 5 support tools."""
        return [
            {
                "name": "lookup_customer",
                "description": "Verify customer identity by ID or email",
                "input_schema": { ... }
            },
            # ... more tools
        ]
    
    def _process_tool_call(self, tool_name: str, tool_input: dict):
        """Execute tool with prerequisite validation."""
        
        # PREREQUISITE: process_refund requires verification
        if tool_name == "process_refund":
            if not self.verified_customer:
                return {
                    "isError": True,
                    "errorCategory": "prerequisite_failed",
                    "message": "Customer must be verified first"
                }
            if not self.refund_policy_checked:
                return {
                    "isError": True,
                    "errorCategory": "prerequisite_failed",
                    "message": "Refund policy must be checked first"
                }
            if tool_input["amount"] > 500:
                # Enforce programmatic escalation
                return {
                    "isError": True,
                    "errorCategory": "policy_limit_exceeded",
                    "isRetryable": False,
                    "message": "Refunds > $500 require escalation",
                    "amount": tool_input["amount"],
                    "escalate": True
                }
        
        # Execute tool (mock)
        if tool_name == "lookup_customer":
            self.verified_customer = tool_input.get("customer_id")
            return {"id": self.verified_customer, "name": "John Doe", ...}
        
        # ... more tool implementations
    
    def run(self, user_input: str):
        """Run the agentic loop."""
        messages = [{"role": "user", "content": user_input}]
        
        while True:
            # Step 1: Send request
            response = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=2048,
                tools=self.tools,
                messages=messages
            )
            
            # Step 2: Check stop_reason
            if response.stop_reason == "end_turn":
                return response.content
            
            if response.stop_reason != "tool_use":
                break
            
            # Step 3 & 4: Execute tools and collect results
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    result = self._process_tool_call(block.name, block.input)
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": str(result)
                    })
            
            # Step 5: Append and loop
            messages.append({"role": "assistant", "content": response.content})
            messages.append({"role": "user", "content": tool_results})

# Test
if __name__ == "__main__":
    agent = CustomerSupportAgent()
    result = agent.run("I want to return order ORD_456")
    print(result)
```

## Submission

- [ ] All test scenarios pass
- [ ] Prerequisite validation works
- [ ] Escalation is enforced programmatically
- [ ] Error responses are structured
- [ ] Code is documented

```bash
touch .status
echo "complete" > .status
git add .
git commit -m "Project 1: Customer support agent with guardrails"
```

---

**Next Project:** [Project 2: Multi-Agent Research Workflow](../project-2-research-workflow/)

Progress auto-detected from `.status` file.
