# Claude Certified Architect – Foundations: Zero-to-Exam Learning System

## Overview
This is an **automated, hands-on learning system** designed to take you from zero to exam-ready for the **Claude Certified Architect – Foundations** certification.

**Key Philosophy:**
- No manual progress marking — progress is **automatically captured** from your learning artifacts
- Heavy emphasis on **hands-on projects and exercises** over passive reading
- Structured by the exam's **5 weighted domains**
- Daily auto-updating dashboard to track readiness

## Exam Structure
- **Format:** 60 scenario-based multiple-choice/multiple-response items
- **Duration:** 120 minutes
- **Passing Score:** 720/1,000 (scaled)
- **Domains & Weights:**

| Domain | Weight | Priority |
|--------|--------|----------|
| Agentic Architecture & Orchestration | 27% | Highest |
| Tool Design & MCP Integration | 18% | High |
| Claude Code Configuration & Workflows | 20% | High |
| Prompt Engineering & Structured Output | 20% | High |
| Context Management & Reliability | 15% | Medium-high |

The existing folders preserve the original workspace paths. Their canonical tutorial mapping is: `01` Agentic Architecture, `02` Tool Design & MCP, `03` Claude Code Configuration, `04` Prompt Engineering, and `05` Context Management.

## Recommended Timeline
- **Intensive:** 8 weeks @ 8–10 hours/week
- **Relaxed:** 12–14 weeks @ 4–5 hours/week

## Success Criteria (Before Scheduling Exam)
✅ Score **85%+ on 3+ timed practice exams**
✅ Score **80%+ in every domain** (minimum 75% in Domain 1)
✅ Complete **all 4 hands-on projects**
✅ Answer 60 questions in **110 minutes or less**
✅ Maintain **error log** with no repeated mistakes
✅ Explain **why incorrect answers are weaker**

---

## Directory Structure

```
├── README.md                      # This file
├── PROGRESS.md                    # Auto-generated daily dashboard
├── READINESS.md                   # Exam readiness checklist
├── progress_tracker.py            # Automated progress calculation script
│
├── /domains/                      # Study materials by domain
│   ├── 01-agentic-architecture/   # Domain 1: 27% weight
│   ├── 02-claude-code-config/     # Domain 2: Tool Design & MCP, 18%
│   ├── 03-prompt-engineering/     # Domain 3: Claude Code Configuration, 20%
│   ├── 04-tool-design-mcp/        # Domain 4: Prompt Engineering, 20%
│   └── 05-context-management/     # Domain 5: 15% weight
│
├── /exercises/                    # Hands-on exercises with auto-grading
│   ├── 01-agentic-loop/
│   ├── 02-multi-agent-systems/
│   ├── 03-mcp-tool-design/
│   └── 04-claude-code-config/
│
├── /projects/                     # Major hands-on implementations
│   ├── project-1-customer-support/
│   ├── project-2-research-workflow/
│   ├── project-3-cicd-review-pipeline/
│   └── project-4-document-extraction/
│
├── /mock-exams/                   # Practice question sets
│   ├── mock-1-50q/
│   ├── mock-2-60q/
│   └── domain-focused-drills/
│
├── /flashcards/                   # Spaced repetition study
│   ├── domain-1-cards.json
│   ├── domain-2-cards.json
│   └── ...
│
├── /notes/                        # Study notes (auto-indexed)
│   ├── INDEX.md
│   └── by-domain/
│
└── /scripts/                      # Automation & progress tracking
    ├── progress_tracker.py
    ├── generate_dashboard.py
    ├── exercise_validator.py
    └── exam_readiness_check.py
```

---

## How Progress is Auto-Tracked

**You don't manually mark anything complete.** Progress is automatically captured from:**

1. **Exercise Completion** — Automated tests validate solutions
2. **Project Milestones** — Git commits trigger milestone detection
3. **Study Notes** — Word count & section completion auto-detected
4. **Mock Exam Scores** — Parsed and aggregated automatically
5. **Flashcard Sessions** — Spaced repetition metrics captured
6. **Daily Commit Activity** — Frequency & consistency tracked

**Daily dashboard updates automatically** — just run:
```bash
python3 scripts/generate_dashboard.py
```

---

## Quick Start

### Week 0: Setup (2–3 hours)
```bash
# You're already here! Next steps:
cd domains/01-agentic-architecture
# Start with: START_HERE.md

# Then:
git add .
git commit -m "Week 0: Setup complete"
```

### Week 1–8: Study & Practice
1. Go to current week's domain
2. Work through study guide
3. Complete hands-on exercises
4. Commit your progress
5. Dashboard auto-updates

### Anytime: Check Your Readiness
```bash
python3 scripts/exam_readiness_check.py
```

---

## Key Success Strategies

| Strategy | Action |
|----------|--------|
| **Master the agentic loop** | Implement 5+ agent variations; internalize `stop_reason` usage |
| **Tool descriptions beat complexity** | Poor descriptions cause misrouting; fix this first |
| **Explicit context passing** | Subagents don't inherit context; practice handoffs |
| **Structured errors > vague messages** | Learn the error response schema |
| **Plan mode for large changes** | Recognize when to use it vs direct execution |
| **Escalate explicitly requested humans** | Do **not** investigate first |
| **Validation is semantic + schema** | JSON Schema prevents syntax errors, not semantic ones |
| **Multi-pass review > single overload** | Practice per-file + integration passes |

---

## Navigation

**Start here based on your role:**

- **Python Developer?** → [Python-focused exercises](/exercises/)
- **JavaScript/Node?** → [TypeScript/JavaScript path](/exercises/)
- **API/Backend focus?** → [Tool Design & MCP](/domains/04-tool-design-mcp/)
- **Need to catch up?** → [Accelerated condensed guide](/domains/)

---

## File Breakdown

- **[PROGRESS.md](PROGRESS.md)** — Your daily dashboard (auto-updated)
- **[READINESS.md](READINESS.md)** — Exam readiness checklist
- **[progress_tracker.py](scripts/progress_tracker.py)** — Core automation engine

---

**Last Updated:** Auto-generated daily
**Your Progress:** See [PROGRESS.md](PROGRESS.md)
**Next Step:** Choose your starting domain below ↓
