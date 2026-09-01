# 🚀 Quick Start Guide

Welcome! This guide gets you from zero to studying in **5 minutes**.

---

## Step 1: Understand Your Learning System (2 min)

This isn't a traditional study guide. Here's what makes it different:

✅ **Automated Progress Tracking** — Your progress updates automatically from:
- Git commits you make while studying
- Exercises you complete
- Mock exam scores
- Study notes you write
- No manual checkbox marking needed

✅ **Hands-On Focus** — You learn by building, not just reading:
- 4 major projects (customer support agent, multi-agent research, etc.)
- 10+ exercises with clear success criteria
- Real Claude API integration from day 1

✅ **Daily Dashboard** — Run this command anytime:
```bash
python3 scripts/progress_tracker.py --dashboard
```
It auto-generates a visual progress report (no manual updates).

✅ **Exam-Aligned** — Structured by the exact 5 domains tested:
1. Agentic Architecture (27% of exam)
2. Tool Design & MCP Integration (18%)
3. Claude Code Configuration & Workflows (20%)
4. Prompt Engineering & Structured Output (20%)
5. Context Management (15%)

The original folder names remain in place: `02-claude-code-config` contains Domain 2 material, `03-prompt-engineering` contains Domain 3 material, and `04-tool-design-mcp` contains Domain 4 material.

---

## Step 2: Take the Baseline Mock Exam (1 min setup + 90 min exam)

**Why baseline first?** Knowing your current strengths and weaknesses focuses your study.

```bash
# Open the mock exam
open mock-exams/mock-1-50q/README.md

# Or just go to:
cd mock-exams/mock-1-50q
# Then read questions.json and fill in my_answers.json
```

**Expected score:** 50-70% is normal at this stage. Don't worry!

**After scoring**, the report tells you which domains to prioritize.

---

## Step 3: Start with Domain 1 (8-10 hours)

Domain 1 is 27% of the exam. Master it first.

```bash
# Go to the domain
cd domains/01-agentic-architecture

# Start here
open START_HERE.md

# Then:
# 1. Read the study guides
# 2. Do the exercises in /exercises/01-agentic-loop/
# 3. Commit your work:
git add .
git commit -m "Week 1: Completed agentic loop exercise"
```

**Each commit updates your progress dashboard automatically.**

---

## Step 4: Track Your Progress Daily

```bash
# Anytime, see your progress:
python3 scripts/progress_tracker.py --dashboard

# This generates PROGRESS.md (updated file in repo)
# Shows: domain scores, mock exam history, project completion, readiness
```

---

## Step 5: Follow the 8-Week Plan

| Week | What to Do |
|------|-----------|
| **Week 0** | ✅ You're here! Take mock-1. Read domain 1 intro. |
| **Week 1** | Study + Exercise: Agentic loop (Domain 1) |
| **Week 2** | Study + Exercise: Multi-agent systems (Domain 1) |
| **Week 3** | Study + Exercise: Tool design & MCP (Domain 2) |
| **Week 4** | Study + Exercise: Claude Code configuration (Domain 3) |
| **Week 5** | Study + Exercise: CI/CD & workflows (Domain 3) |
| **Week 6** | Study + Exercise: Prompt engineering & structured output (Domain 4) |
| **Week 7** | Study + Exercise: Context management (Domain 5) |
| **Week 8** | Mock exams (mock-2-60q), review, readiness check |

---

## Key File Locations

```
├── README.md                         ← Full project overview
├── PROGRESS.md                       ← Your auto-updated dashboard
├── READINESS.md                      ← Exam readiness checklist
│
├── domains/
│   ├── 01-agentic-architecture/     ← Domain 1 (27% weight)
│   │   └── START_HERE.md            ← Begin here
│   ├── 02-claude-code-config/       ← Domain 2: Tool Design & MCP, 18%
│   ├── 03-prompt-engineering/       ← Domain 3: Claude Code Configuration, 20%
│   ├── 04-tool-design-mcp/          ← Domain 4: Prompt Engineering, 20%
│   └── 05-context-management/       ← Domain 5
│
├── exercises/
│   ├── 01-agentic-loop/             ← Exercise with template code
│   └── ...more exercises
│
├── projects/
│   ├── project-1-customer-support/  ← Build real agent (8-12 hrs)
│   └── ...3 more major projects
│
├── mock-exams/
│   ├── mock-1-50q/                  ← 50-question baseline
│   └── mock-2-60q/                  ← 60-question full exam sim
│
└── scripts/
    ├── progress_tracker.py          ← Generate dashboard
    └── score_mock_exam.py           ← Score and analyze exams
```

---

## Success Workflow

**Every time you complete something:**

1. ✅ **Complete the work** (read, exercise, project, mock exam)
2. 📝 **Commit to git:**
   ```bash
   git add .
   git commit -m "Descriptive message"
   ```
3. 📊 **Check progress** (once a day):
   ```bash
   python3 scripts/progress_tracker.py --dashboard
   ```
4. ➡️ **Move to next task**

That's it. The dashboard auto-updates. No manual marking.

---

## Common Questions

**Q: How do I know if I'm on track?**  
A: Run `python3 scripts/progress_tracker.py --dashboard`. If you see "🟡 ON TRACK" or "🟢 READY TO SCHEDULE", you're good.

**Q: What if I get stuck on an exercise?**  
A: Check the reference links in the exercise README. Re-read that section of the study guide. Don't move on until it clicks.

**Q: Can I skip to a later domain?**  
A: No. Domain 1 (Agentic Architecture) is foundational. Later domains build on it. Weak Domain 1 = weak overall score.

**Q: How much time should I spend daily?**  
A: 1–2 hours is ideal. Consistency beats cramming. The system works best with steady daily commits.

**Q: Can I use a different programming language?**  
A: Yes. All exercise templates show Python and JavaScript. Translate to your language.

**Q: When should I take mock-2?**  
A: After completing domains 1-4 (around week 6). Use it to assess final readiness.

**Q: What if my mock exam score is low?**  
A: That's data. Use the domain breakdown to identify weak areas. Re-read, redo exercises, then retry.

---

## 🎯 Your First 30 Minutes

1. **Right now** (5 min): Read this guide completely
2. **Next** (1 min): Make first commit
   ```bash
   git add README.md READINESS.md domains/*/START_HERE.md
   git commit -m "Initial setup: Claude Certified Architect learning system"
   ```
3. **Then** (5 min): Generate your first dashboard
   ```bash
   python3 scripts/progress_tracker.py --dashboard
   ```
4. **View** (2 min): Open `PROGRESS.md` to see your current status
5. **Decide** (12 min): Take baseline mock or start Domain 1?
   - **Baseline first** (recommended): 90 min to take mock-1-50q
   - **Jump to study** (if confident): Go to `domains/01-agentic-architecture/START_HERE.md`

---

## 🚀 Ready to Start?

### Path A: Baseline First (Recommended)
```bash
cd mock-exams/mock-1-50q
open README.md
# Follow instructions to take exam
# Then: python3 ../../scripts/score_mock_exam.py my_answers.json answer_key.json mock-1-50q
```

### Path B: Start Studying Now
```bash
cd domains/01-agentic-architecture
open START_HERE.md
# Begin with study materials and exercises
```

---

**Questions?** Check the full [README.md](README.md) for comprehensive system documentation.

**Let's go! 🎓**
