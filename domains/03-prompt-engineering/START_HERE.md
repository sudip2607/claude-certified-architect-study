# Domain 3: Prompt Engineering & Structured Output

**Exam Weight:** 20% (High Priority)  
**Status:** 📋 Not Started

Extract reliable, valid structured data from LLM outputs using prompts, schemas, and validation loops.

---

## Learning Path

### Week 6: Prompt Engineering & Few-Shot Learning

**Topics:**
- Explicit criteria instead of vague "be conservative" language
- Few-shot examples for ambiguous cases
- Example diversity (complete, missing, ambiguous, conflicts)
- Field-level confidence and source provenance
- Validation feedback and retry loops

**Hands-On:** Build document extraction spec
- Required fields (no nulls)
- Nullable fields (explicitly null)
- Enum with "other" + details
- Confidence + source excerpts
- 3-4 few-shot examples
- Validation feedback prompt

### Week 6 (Cont): Tool Use + JSON Schema

**Topics:**
- JSON Schema for syntactic validity (not semantic correctness)
- Required vs optional/nullable fields
- Enums with "unclear" or "other"
- `tool_choice: "any"` for guaranteed structure
- Semantic validation AFTER schema validation
- Retry with specific error feedback

**Hands-On:** Implement invoice extraction
- Tool-based endpoint
- JSON Schema enforcement
- Semantic validation rules
- Retry loop for errors

---

## Critical Insight

> JSON Schema + tool_use prevents **syntax errors**. 
> It does NOT guarantee **semantic correctness**.

Validation happens in layers:
1. **Syntax** (Schema) — Valid JSON structure
2. **Type** (Schema) — Correct field types
3. **Semantic** (Prompt logic) — Is the extracted data actually correct?

---

**Next:** [Read domain-3 study guide](./03-prompt-engineering/)

Progress auto-tracked from commits and exercises.
