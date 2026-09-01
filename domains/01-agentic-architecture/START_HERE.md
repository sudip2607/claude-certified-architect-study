# Domain 1: Agentic Architecture & Orchestration

**Exam Weight:** 27% (Highest Priority)
**Status:** 📋 Not Started

This is the **single most important domain**. 27% of exam questions test agentic concepts. Weak performance here tanks overall scores.

---

## Learning Path

### Week 1: The Agentic Loop (Mandatory Foundation)

**Time:** 8-10 hours  
**Outcome:** You can draw, explain, and implement the loop from memory

Start with → [1-agentic-loop-fundamentals.md](./01-agentic-loop-fundamentals.md)

**Topics Covered:**
1. ✓ Agentic loop lifecycle (5 steps)
2. ✓ `stop_reason` and why it's critical
3. ✓ Tool-result context requirements
4. ✓ Why parsing prose is insufficient
5. ✓ Tool use vs end_turn detection

**Hands-On:**
- Implement a 2-tool agent in your language of choice
- Test 3 scenarios: success, retryable error, non-retryable error
- Use `tool_choice="any"` when the turn must take an action
- Add structured error responses and a turn cap
- Flashcards: 15 cards on loop mechanics

**Success Metric:** 
- Can implement a working agent loop without notes
- Understand the **why** behind each step

---

### Week 2: Multi-Agent Systems & Delegation

**Time:** 8-10 hours  
**Outcome:** Design coordinator-subagent systems confidently

Next → [2-multi-agent-systems.md](./02-multi-agent-systems.md)

**Topics Covered:**
1. ✓ Coordinator vs subagent role separation
2. ✓ Why subagents don't inherit parent context
3. ✓ Explicit context passing and structured handoffs
4. ✓ Task tool and allowedTools restrictions
5. ✓ Parallel subagent execution
6. ✓ Dynamic vs fixed decomposition

**Hands-On:**
- Build research workflow: 1 coordinator + 2 subagents
- Implement prerequisite gates (hooks/before rules)
- Create normalized handoff format (customer ID, issue, findings, action)

**Success Metric:**
- Design a multi-agent system on whiteboard that passes review
- Explain why explicit context passing is non-negotiable

---

## Quick Reference: Key Concepts

### The Agentic Loop (5 Steps)

```
1. Send request to model
2. Check stop_reason
   ├─ If "tool_use" → Go to step 3
   └─ If "end_turn" → Go to step 6
3. Execute requested tool(s)
4. Append tool results to context
5. Call model again → Go to step 2
6. End
```

### Why Each Step Matters

| Step | Why Critical | Common Mistake |
|------|-------------|-----------------|
| 1 | Sets initial context | Incomplete/ambiguous prompt |
| 2 | Determines control flow | Ignoring stop_reason; parsing prose instead |
| 3 | Executes the action | Over-trusting model's tool choice without validation |
| 4 | Enables subsequent reasoning | Losing tool results; not including full context |
| 5 | Continues reasoning | Assuming single call is enough |

### Tool Choice Modes

```
tool_choice: "auto"     → Model may respond with text or tool
tool_choice: "any"      → Model MUST call some tool (not text)
tool_choice: "tool_x"   → Model MUST call specific tool (forced)
```

**When to use each:**
- `auto`: Best when a plain-text response or clarifying question may be appropriate.
- `any`: Use when some tool action is structurally required, but the specific tool depends on input.
- `forced`: One named tool for schema-shaped output; it does not replace a deterministic gate for critical actions.

> For exercise work in this course, prefer `tool_choice="any"` on tool-required turns and include a turn limit plus structured error payloads.

---

## Study Materials

| File | Type | Hours | Status |
|------|------|-------|--------|
| [1-agentic-loop-fundamentals.md](./01-agentic-loop-fundamentals.md) | Study | 2 | 📋 |
| [2-multi-agent-systems.md](./02-multi-agent-systems.md) | Study | 2 | 📋 |
| [decision-trees.md](./decision-trees.md) | Reference | 0.5 | 📋 |
| Exercises → `/exercises/01-agentic-loop/` | Hands-On | 3 | 📋 |
| Exercises → `/exercises/02-multi-agent-systems/` | Hands-On | 3 | 📋 |
| Flashcards → `/flashcards/domain-1-cards.json` | Drill | 1 | 📋 |
| Mock Domain Drills | Practice | 2 | 📋 |

---

## Flashcard Prompts to Memorize

1. **Q: The model returns `stop_reason: "tool_use"`. What's next?**
   A: Execute the tool(s) and append results to context. Call model again.

2. **Q: You receive tool output but never use it. What happens?**
   A: Model lacks context for next step. It can't reason about the result. This breaks the loop.

3. **Q: When is `tool_choice: "any"` appropriate?**
   A: When the turn must call some tool. Use `"auto"` when a clarifying or text response may be correct.

4. **Q: A subagent needs parent context. How do you pass it?**
   A: Explicitly include relevant parent findings in the subagent task prompt. Don't assume inheritance.

5. **Q: You see tool output but message parsing is failing. What's the root issue?**
   A: You're checking prose instead of `stop_reason`. Prose is unreliable; use structured signals.

---

## Common Exam Mistakes in Domain 1

❌ **Mistake 1:** "Parsing the model's response text for 'I used tool X'" 
✅ **Correct:** Use `stop_reason` field

❌ **Mistake 2:** "One API call is enough; just tell the model what to do"
✅ **Correct:** Multiple turns required; tool results must be added to context

❌ **Mistake 3:** "Subagents automatically have access to parent findings"
✅ **Correct:** Explicit context passing required

❌ **Mistake 4:** "Use `tool_choice: "any"` for every production-agent turn"
✅ **Correct:** Use `"auto"` by default; reserve `"any"` for turns that must take an action

❌ **Mistake 5:** "Return vague errors from tools; the model will figure it out"
✅ **Correct:** Structured error responses (isError, errorCategory, isRetryable) are essential

---

## Next Steps

1. **Read** [1-agentic-loop-fundamentals.md](./01-agentic-loop-fundamentals.md) (30 min)
2. **Implement** a 2-tool agent in `/exercises/01-agentic-loop/`
3. **Commit** your work: `git add . && git commit -m "Week 1: Complete agentic loop implementation"`
4. **Study** flashcards 5 min daily
5. **Move to** Week 2 materials

---

## Progress Tracking

Your progress here auto-updates based on:
- ✅ Commits to `/domains/01-agentic-architecture/` 
- ✅ Completed files in `/exercises/01-agentic-loop/`
- ✅ Mock exam scores for Domain 1 questions
- ✅ Study notes word count

**Current Status:** {{ auto-calculated from repo }}

---

Last Updated: Auto-generated from git history
