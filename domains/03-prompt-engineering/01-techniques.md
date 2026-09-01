# Domain 3: Claude Code Configuration & Workflows

**Exam Weight:** 20% | **Status:** Study materials

> **Tutorial alignment:** This folder retains its legacy name, but it now represents Claude Code Configuration & Workflows. Keep team settings in the repository, personal settings under `~/.claude/`, and use headless `-p` mode with scoped permissions and a timeout for CI.

## Tutorial Core

| Need | Correct location or mechanism |
|---|---|
| Durable project instructions | `CLAUDE.md`, optionally layered by directory |
| Shared MCP server | Project-root `.mcp.json` |
| Personal, cross-project MCP server | `~/.claude.json` |
| Team permission boundary | `.claude/settings.json` with allow/deny rules and hooks |
| Noisy sub-task | `context: fork`, returning only a summary |
| Automated CI invocation | `claude -p`, scoped tools, hard timeout, and structured output or exit code |

---

## Core Techniques

### 1. Few-Shot Prompting (Most Effective)

**Zero-shot** (generic):
```
Input: "Summarize this text"
Output: Often poor quality
```

**Few-shot** (examples):
```
Examples:
1. Input: "The cat sat on the mat"
   Output: "A cat is resting on a mat"

2. Input: "Birds fly in the sky"
   Output: "Birds are flying in the air"

Now: "Fish swim in water"
Output: [MUCH BETTER QUALITY]
```

**Rule:** 3-5 high-quality examples >> generic instruction

### 2. JSON Schema for Structured Output

```python
from anthropic import Anthropic

client = Anthropic()

response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=1024,
    messages=[{
        "role": "user",
        "content": "Extract person's info from: John Smith, 42 years old, Software Engineer"
    }],
    response_format={
        "type": "json_schema",
        "json_schema": {
            "name": "PersonInfo",
            "schema": {
                "type": "object",
                "properties": {
                    "name": {"type": "string"},
                    "age": {"type": "integer"},
                    "profession": {"type": "string"}
                },
                "required": ["name", "age", "profession"]
            }
        }
    }
)

# A schema-shaped response still needs business-rule validation.
# Shape validity does not establish factual or semantic correctness.
```

**Why:** Schema constraints improve output shape. They do not remove the need to validate business rules, source grounding, or missing facts.

### 3. Validation Loop (Check Output)

```python
def generate_and_validate(user_input: str):
    max_attempts = 3
    
    for attempt in range(max_attempts):
        # Generate
        response = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            messages=[{
                "role": "user",
                "content": f"Generate code for: {user_input}"
            }]
        )
        
        output = response.content[0].text
        
        # Validate
        if is_valid_code(output) and imports_exist(output):
            return output
        else:
            # Retry with feedback
            print(f"Invalid on attempt {attempt+1}, retrying...")
    
    raise ValueError("Could not generate valid code after 3 attempts")

def is_valid_code(code: str) -> bool:
    try:
        compile(code, '<string>', 'exec')
        return True
    except SyntaxError:
        return False

def imports_exist(code: str) -> bool:
    # Check that imports are available
    pass
```

**Why:** Guarantees output quality before using it

---

## Key Patterns

### Pattern 1: Role Playing

```
"You are an expert Python code reviewer.
Review this code and identify:
1. Performance issues
2. Security vulnerabilities
3. Code style problems

Be strict but constructive."
```

**Effect:** Claude becomes more critical, thorough

### Pattern 2: Chain-of-Thought

```
"Solve this step-by-step:
1. First, identify what we're looking for
2. Then, check each candidate
3. Finally, explain why the answer is correct"
```

**Effect:** Better reasoning, explainability

### Pattern 3: Negative Examples

```
"DO NOT respond like this:
- Generic platitudes
- Incomplete code
- Without error handling

DO respond by:
- Being specific
- Including error handling
- Explaining trade-offs"
```

**Effect:** Claude avoids common mistakes

---

## Validation Loop Decision Tree

```
Need structured output?
├─ YES, JSON-parseable → Use JSON Schema
├─ YES, but complex → Use JSON Schema + validation loop
└─ NO → Use string output with validation checks
```

---

## Quick Reference: Techniques by Goal

| Goal | Technique |
|------|-----------|
| Improve output quality | Few-shot examples |
| Guarantee valid output | JSON Schema |
| Ensure constraints | Validation loop |
| Better reasoning | Chain-of-thought |
| Eliminate bad patterns | Negative examples |
| More expert-like | Role playing |

---

**Learn More:** Detailed examples in START_HERE.md

**Next:** Domain 4 study guide
