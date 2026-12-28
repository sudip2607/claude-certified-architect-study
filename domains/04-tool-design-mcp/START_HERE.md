# Domain 4: Prompt Engineering & Structured Output

**Exam weight:** 20%
**Folder note:** The legacy directory name is retained for compatibility. Its canonical topic is Prompt Engineering & Structured Output.

## Learning path

1. Read [Prompt Engineering & Structured Output](./01-tool-fundamentals.md).
2. Replace vague directions with explicit report/skip criteria.
3. Add 2–4 few-shot examples for ambiguous cases.
4. Build a forced JSON Schema tool with optional and nullable fields.
5. Add semantic validation and a retry containing the exact validation error.
6. Decide when synchronous and batch processing are appropriate.
7. Compare a single-pass review with per-file plus integration review passes.

## Hands-on output

Build one extraction prompt with:

- a JSON Schema;
- one required field;
- one nullable field;
- an `other` enum plus detail field;
- one line-item total validation;
- one retry example containing the failed result and validation error.

Run the document in two formats and verify that the output shape remains stable.

## Critical distinctions

| Question | Correct rule |
|---|---|
| Does strict schema validation prove factual accuracy? | No. It guarantees shape, not semantic correctness. |
| What if required information is absent from the source? | Return unknown/null; retrying the same source cannot create the missing fact. |
| When are few-shot examples strongest? | For ambiguous judgments and exact output-format consistency. |
| When is batch processing appropriate? | For latency-tolerant, non-blocking, independent work. |

Progress is tracked from completed exercises and project implementations.
