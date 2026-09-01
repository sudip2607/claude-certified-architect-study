# 🎯 Exam Readiness Checklist

**Use this to validate you're ready to schedule the exam.** All items must be checked before scheduling.

## Success Criteria (All Required)

### Domain Mastery
- [ ] **85%+ average** across all 5 domains (scored via mock exams)
  - [ ] Domain 1 (Agentic Arch): 80%+ minimum (this is 27% of exam)
  - [ ] Domain 2 (Tool Design & MCP): 80%+
  - [ ] Domain 3 (Claude Code Configuration): 80%+
  - [ ] Domain 4 (Prompt Engineering & Structured Output): 80%+
  - [ ] Domain 5 (Context Mgmt): 80%+

### Practice Testing
- [ ] **3+ full-length mock exams** completed
  - [ ] Mock-1-50q: ✓ Completed | Score: _____ | Date: _______
  - [ ] Mock-2-60q: ✓ Completed | Score: _____ | Date: _______
  - [ ] Domain-focused drills: ✓ Completed | Weakest area: _______
- [ ] **Average mock score: 720+ (80%+)**
- [ ] **Time management:** Can complete 60 questions in **110 minutes or less**
- [ ] **Answer confidence:** Can explain why wrong answers are weaker

### Hands-On Projects
- [ ] **Project 1 - Customer Support Agent:** Complete with hooks, prerequisites, structured errors
  - Status: ✓ Complete | Commit: _______ | Date: _______
- [ ] **Project 2 - Multi-Agent Research:** Coordinator + 2 subagents with explicit context passing
  - Status: ✓ Complete | Commit: _______ | Date: _______
- [ ] **Project 3 - CI/CD Review Pipeline:** JSON schema output, `-p` flag, independent review
  - Status: ✓ Complete | Commit: _______ | Date: _______
- [ ] **Project 4 - Document Extraction:** Few-shot examples, validation feedback, provenance
  - Status: ✓ Complete | Commit: _______ | Date: _______

### Knowledge Validation
- [ ] Can define and explain these **without notes:**
  - [ ] The agentic loop and when to check `stop_reason`
  - [ ] Why tool-result context is required for subsequent reasoning
  - [ ] Coordinator vs subagent isolation and explicit handoffs
  - [ ] Tool description quality vs routing complexity
  - [ ] Tool-result semantics: `is_error: false` for valid empty results and `true` for execution failures
  - [ ] `tool_choice: auto` vs `any` vs forced tool
  - [ ] Difference between JSON Schema validation and semantic validation
  - [ ] Why progressive summarization loses critical details
  - [ ] Escalation triggers (explicit human request, ambiguous policy, etc.)
  - [ ] Domain 1: The agentic loop lifecycle (could teach it)
  - [ ] Domain 2: Tool descriptions, MCP roles, least privilege, and `tool_choice`
  - [ ] Domain 3: `CLAUDE.md`, project versus user config, `context: fork`, and `-p` CI mode
  - [ ] Domain 4: Explicit criteria, targeted few-shot examples, and shape versus semantic correctness
  - [ ] Domain 5: Provenance preservation (claim → evidence → source)

### Error Log & Continuous Improvement
- [ ] **Error log created** with columns: Date | Domain | Concept | What I believed | Correct rule | Evidence | Retest date
- [ ] **No repeated mistakes** on retests
- [ ] **Identify worst domain** and drill it 2x more than others

### Study Consistency
- [ ] **At least 3 commits per week** to GitHub (shows consistent study)
- [ ] **No more than 5 days without study** (momentum is critical)
- [ ] **Daily 30-60 min sessions** better than weekend cramming

### Readiness Signals
- [ ] **Overall dashboard readiness: 85%+**
  ```bash
  python3 scripts/progress_tracker.py --dashboard
  ```
  Run this. If you see **85% or higher overall**, proceed to scheduling.

---

## Pre-Exam Prep (Week Before Exam)

- [ ] **Day 6 (5 days before exam):** Final full-length mock (target: 85%+, time: <110 min)
- [ ] **Day 5-4:** Review **highest-miss-rate questions** from all mocks
  - Which 10 questions did you get wrong most frequently?
  - Spend 30 min per question understanding why
- [ ] **Day 3:** Focused drill on Domain 1 (Agentic Architecture — 27% of exam)
  - This is the highest-weighted domain
  - If weak here, overall score will suffer
- [ ] **Day 2:** Light review, flashcards only
  - 15 min flashcard session
  - Review your error log
  - No new material
- [ ] **Day 1 (Exam day):** 
  - Review one high-confidence project (builds confidence)
  - Don't cram or review weak areas (increases anxiety)
  - Get good sleep the night before
  - Eat well before exam
  - Bring water/snacks

---

## Exam Day Strategy

**Time Budget for 60 Questions in 120 Minutes:**
- Questions 1-20: 30 min (1.5 min/q)
- Questions 21-50: 45 min (1.5 min/q)
- Questions 51-60: 20 min (2 min/q for harder scenarios)
- **Reserve 10 min:** for review & bubble-check

**Question Approach:**
1. Read the scenario completely (don't skim)
2. Identify the **primary failure mode** the question is testing
3. Eliminate obviously wrong answers first
4. Narrow to 2-3 options by asking: "Is this a prompt-only solution vs deterministic control?"
5. Mark uncertain questions; return in review phase

**Red Flags (pick most conservative option):**
- Prompt-only solution for mandatory ordering → Wrong
- Unrestricted tool access when least-privilege needed → Wrong
- Broad summarization where attention-dilution is the problem → Wrong
- Single-pass review where multi-pass is feasible → Wrong
- No human escalation when explicitly requested → Wrong

---

## Decision-Tree Shortcuts

When you see this scenario...
| Scenario | Pick This | Why |
|----------|-----------|-----|
| "Must verify before refund" | Programmatic enforcement / hooks | Prompts don't enforce |
| "Wrong tools chosen repeatedly" | Improve tool names & descriptions | Descriptions drive selection |
| "Subagent needs parent data" | Pass context explicitly | Subagents don't inherit context |
| "Research is incompletely covered" | Better decomposition | Coordinator issue |
| "Large architecture question" | Plan mode | Designed for big decisions |
| "Focused known bug fix" | Direct execution | No need for planning |
| "Multiple customer matches" | Ask for clarifiers; don't guess | Reliability requirement |
| "Verbose tool output" | Trim + preserve facts separately | Context management |
| "CI is hanging" | Use `-p` / `--print` | Non-interactive execution |
| "Need guaranteed structure" | Force a schema-defined named tool | Guarantees shape, not factual correctness |
| "Overnight workload" | Batch API | Fits bulk, independent, non-urgent work only |

---

## Final Checklist Before Clicking "Schedule Exam"

- [ ] Overall readiness: **85%+**
- [ ] Mock exam average: **80%+ (720+)**
- [ ] All 4 projects: **Complete**
- [ ] Error log: **Maintained, no repeats**
- [ ] Time management: **60q in 110 min, proven**
- [ ] Confidence: **"I can explain why wrong answers fail"**
- [ ] Sleep: **8+ hours the night before**

---

**Once all items are checked, you are cleared to schedule.**

**Exam URL:** [Claude Certification](https://www.anthropic.com/claude-certification)

Good luck! 🎓
