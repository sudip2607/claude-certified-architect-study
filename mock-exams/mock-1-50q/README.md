# Mock Exam 1: Five-Question Starter Assessment

**Purpose:** Check the core concepts before beginning the full study plan
**Time Limit:** 15 minutes (3 minutes per question)
**Format:** One question from each exam domain, including one multiple-select item
**Passing Score:** 80%+ (4/5 correct)

> This starter assessment is not a 50-question full mock. Complete it as an early diagnostic, then use full 60-question mocks later in the study plan.

---

## How to Take This Exam

1. **Open:** `questions.json` in this directory
2. **Answer:** Record your answers in `my_answers.json` (template provided)
3. **Score:** Run the scoring script:
   ```bash
   python3 ../../scripts/score_mock_exam.py my_answers.json answer_key.json mock-1-starter
   ```
4. **Review:** Check `REPORT.md` for breakdown

---

## Exam Strategy for This Mock

- **Don't cram beforehand** — baseline is more valuable than a inflated score
- **Set a timer:** 90 minutes exactly
- **Mark uncertain:** Use format below to flag questions for review
- **Work steadily:** Don't spend > 3 minutes on any one question
- **Review only if time remains:** Don't change confident answers

---

## Files in This Directory

- `questions.json` — Five starter questions with scenarios
- `answer_key.json` — Correct answers (use after exam)
- `my_answers.json` — **Your answers** (template)
- `REPORT.md` — Auto-generated after scoring
- `results.json` — Structured results for dashboard

---

## Template: my_answers.json

```json
{
  "1": "B",
  "2": ["A", "C"],
  "3": "D",
  "4": ["A", "C"],
  "5": "B"
}
```

**Notes:**
- Single-select questions: answer is a string ("A", "B", etc.)
- Multiple-select questions: answer is an array (["A", "C"])
- The `questions.json` file will indicate which are multiple-select

---

## Expected Domain Distribution

| Domain | # Questions | Weight |
|--------|-------------|--------|
| Agentic Architecture | 2 | 40% |
| Tool Design & MCP | 1 | 20% |
| Claude Code Config | 1 | 20% |
| Prompt Engineering | 1 | 20% |
| Context Management | 0 | 0% |
| **Total** | **5** | **100%** |

---

## After Scoring

- **5/5:** Good diagnostic result; confirm each explanation without relying on luck
- **4/5:** On track; review the missed objective before advancing
- **0–3/5:** Start with Domain 1's `00-start-from-zero.md`; this is an expected baseline

---

**Ready?** [Take the exam →](./questions.json)

Good luck! 🎓
