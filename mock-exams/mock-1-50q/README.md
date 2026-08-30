# Mock Exam 1: Foundation Assessment (50 Questions)

**Purpose:** Establish baseline across all 5 domains  
**Time Limit:** 90 minutes (1.8 min per question)  
**Format:** Scenario-based multiple choice and multiple response  
**Passing Score:** 72%+ (36/50 correct)

---

## How to Take This Exam

1. **Open:** `questions.json` in this directory
2. **Answer:** Record your answers in `my_answers.json` (template provided)
3. **Score:** Run the scoring script:
   ```bash
   python3 ../../scripts/score_mock_exam.py my_answers.json answer_key.json mock-1-50q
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

- `questions.json` — All 50 questions with scenarios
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
  ...
  "50": "A"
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
| Agentic Architecture | 14 | 27% |
| Claude Code Config | 10 | 20% |
| Prompt Engineering | 10 | 20% |
| Tool Design & MCP | 9 | 18% |
| Context Management | 7 | 15% |
| **Total** | **50** | **100%** |

---

## After Scoring

- **36+ correct (72%+):** On track; move to study phase
- **30-35 correct (60-71%):** Review weak domain; re-read study guide
- **< 30 correct (< 60%):** Start from domain 1 basics; no worries, baseline is normal

---

**Ready?** [Take the exam →](./questions.json)

Good luck! 🎓
