# Domain 5: Context Management & Reliability

**Exam Weight:** 15% (Medium-High Priority)  
**Status:** 📋 Not Started

Manage limited context, prevent information loss, escalate appropriately, and preserve provenance.

---

## Learning Path

### Week 7: Context Layers, Trimming & Reliability

**Topics:**
- Tool output trimming and summarization risks
- Structured "case facts" separate from conversation
- Persistent facts prevent "lost in the middle" effects
- Scratchpad files for long-running exploration
- Provenance preservation: claim → evidence → source → confidence

**Hands-On:** Design durable context structure
```
Case facts:      Customer ID, Order ID, Amount, Date, Status
Current issues:  Each issue, evidence, policy status, next action
Tool summary:    Only relevant fields (not entire response)
Handoff record:  Root cause, action, recommendation
Conversation:    Non-critical narrative
```

### Week 7 (Cont): Escalation & Confidence

**Topics:**
- Escalation triggers (explicit request, ambiguous policy, no progress, multiple matches)
- Confidence calibration using labeled data
- Stratified sampling by field/document
- When to ask for clarification vs proceeding

**Hands-On:** Build escalation logic
- Immediate escalation for explicit human request (no investigation)
- Policy ambiguity → escalate
- Multiple customer matches → ask for ID (don't guess)
- Preserve findings in structured handoff

---

## Critical Rules

| Situation | Action | Why |
|-----------|--------|-----|
| User says "I need a human" | Escalate immediately | Explicit request trumps everything |
| Policy is ambiguous/missing | Escalate | Avoid guessing on business rules |
| Multiple customer matches | Ask for clarifier | Don't guess customer identity |
| No progress after 2 attempts | Escalate | Agent is stuck |
| Verbose tool output | Trim to essentials + preserve separately | Context limits mean every token counts |
| Sources conflict | Keep both with dates & confidence | Transparency > single answer |

---

## Provenance Format

```
Claim: "Refund amount is $50"
Evidence: "Invoice total: $50.00"
Source: "order_12345/invoice.pdf"
Date: "2024-01-15"
Confidence: 0.95
```

---

**Next:** [Read domain-5 study guide](./05-context-management/)

Progress auto-tracked from exercises and real implementations.
