# Domain 4: Prompt Engineering & Structured Output

**Exam weight:** 20%
**Legacy file name:** The path is retained for compatibility; this lesson covers prompting and structured output, not MCP.

## 1. Replace vague directions with explicit criteria

Weak:

> Review the code carefully and report only serious issues.

Stronger:

> Report only reproducible bugs, security vulnerabilities, and cross-file integration failures. Skip local style, naming preferences, and uncertain speculation. For every finding, include file, evidence, impact, and suggested fix.

Explicit categories reduce false positives more reliably than generic instructions such as “be conservative.”

## 2. Use focused few-shot examples

Use 2–4 examples when the expected judgment is ambiguous. Each example should show:

- the input;
- the selected action;
- why a plausible alternative is wrong;
- the required output format.

Examples should help the model generalize, not merely reproduce one fixed case.

## 3. Enforce a structured shape

Define a JSON Schema and return data through tool use.

```json
{
  "type": "object",
  "properties": {
    "invoice_number": { "type": ["string", "null"] },
    "total": { "type": ["number", "null"] },
    "category": {
      "type": "string",
      "enum": ["invoice", "receipt", "other", "unclear"]
    },
    "category_detail": { "type": ["string", "null"] }
  },
  "required": ["invoice_number", "total", "category"],
  "additionalProperties": false
}
```

Make a field optional or nullable when the source may not contain it. Do not force fabrication merely to satisfy a required field.

## 4. Separate schema validity from semantic validity

Strict tool/schema output can prevent invalid JSON syntax, but it cannot prove:

- that a value came from the source;
- that line items sum to the stated total;
- that a value belongs in the correct field;
- that conflicting source values have been reconciled.

Add semantic validation after extraction.

## 5. Retry with exact feedback

A useful retry contains:

1. the original source;
2. the failed extraction;
3. the exact validation error;
4. a request to correct the output.

Retry helps with structural and formatting mistakes. It does not help when the information exists only in a document that was never provided.

## 6. Select the correct batch strategy

Use the Message Batches API for:

- overnight reports;
- non-blocking audits;
- weekly analysis;
- independent document processing.

Do not use it for blocking pre-merge checks. Batch processing can take up to 24 hours, has no guaranteed latency SLA, and cannot run a multi-turn tool loop inside one batch request.

Use `custom_id` to match requests and responses and resubmit only failed items.

## 7. Use independent and multi-pass reviews

For generated code, use a fresh review instance without the generator’s reasoning context.

For large reviews:

1. run one focused pass per file for local issues;
2. run a separate integration pass for cross-file data flow.

This avoids attention dilution better than putting every file into one review pass.

## Hands-on output

Build one extraction pipeline and one review pipeline:

- extraction: nullable fields, enum fallback, semantic total validation, retry;
- review: explicit report/skip criteria, structured findings, per-file pass, integration pass.
