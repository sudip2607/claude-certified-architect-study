# Domain 2: Tool Design & MCP Integration

**Exam Weight:** 18% | **Status:** Study materials

> **Tutorial alignment:** This folder retains its legacy name, but it now represents Tool Design & MCP Integration. Treat tool descriptions as routing instructions; use `auto` unless an action is guaranteed; mark empty successful results with `is_error: false`; and scope every agent to only the tools it needs.

## Tutorial Core

| Concept | Exam-ready rule |
|---|---|
| Tool description | State what it does, when to use it, parameter format, and return value. |
| `tool_choice` | `auto` by default; `any` when some action must happen; name a tool to force schema-shaped output. |
| `is_error` | `false` for valid empty results; `true` only when execution itself failed. |
| MCP | Host contains one client per server; server exposes tools, resources, and prompts. |
| Least privilege | Expose only the small task-relevant tool set; tool output is untrusted data. |

## MCP Transport Choice

Use `stdio` for a local subprocess or local filesystem-adjacent tool. Use HTTP-based transport for a remote, centrally shared integration.

---

## Essential Concepts

### CLAUDE.md Hierarchy

Three levels of configuration:

```
~/.claude/CLAUDE.md          ← User level (personal, all workspaces)
    ↑
project/CLAUDE.md            ← Project level (team, version-controlled)
    ↑
project/.claude/rules/       ← Directory level (specific rules)
```

**Rule:** More specific level overrides less specific.

**Key difference:**
- **User config** (~/.claude/): Personal preferences, experiments
- **Project config** (project/): Team standards, version-controlled, committed to git

### CLAUDE.md Example

```yaml
# Project level: version-controlled
commands:
  /review: "Review code for issues"
  /test: "Run test suite"

rules:
  - path: "src/api/**"
    instructions: "Follow REST /api/v1/resource/:id pattern"
    
  - path: "**/*.test.ts"
    instructions: "Tests must have descriptive names and cover edge cases"

skills:
  codebase-analysis:
    allowed-tools: ["read", "grep", "grep"]
    context: fork  # Don't pollute main context
```

### Path-Glob Rules

Use glob patterns to apply rules to matching files:

```yaml
rules:
  - path: "src/api/**"      # Matches: src/api/*, src/api/v1/*, etc.
    instructions: "..."
  
  - path: "**/*.test.ts"    # Matches: test.ts in any folder
    instructions: "..."
  
  - path: "*.md"            # Matches: README.md, etc. in root only
    instructions: "..."
```

### Skills with context: fork

When a skill doesn't need main context:

```yaml
skills:
  analysis-tool:
    context: fork            # Fresh context, doesn't pollute main
    allowed-tools:
      - read
      - grep
      - glob
    instructions: "Do analysis without affecting main context"
```

**Why:** Keeps main conversation clean, focused.

---

## Quick Reference: When to Use What

| Need | Where | Why |
|------|-------|-----|
| Personal slash command | ~/.claude/commands/ | Personal only |
| Team command | project/.claude/commands/ | Shared, in git |
| API style rule | project/.claude/rules/api.md | Version-controlled |
| Test naming rule | project/.claude/rules/testing.md | Enforced for team |
| Non-blocking analysis skill | project/.claude/skills/ | Fork context |

---

## Plan Mode vs Direct Execution

| Situation | Use |
|-----------|-----|
| "Refactor large codebase" | Plan mode (explore options first) |
| "Fix bug in file X" | Direct execution (targeted, known change) |
| "Migrate to new framework" | Plan mode (needs strategy) |
| "Update function signature" | Direct execution (single change) |

---

## CI/CD Integration

### Non-interactive Execution
```bash
claude code --run myfile.py -p  # -p = print mode (non-blocking)
```

### JSON Schema Output
```bash
claude code --run checker.py --output-format json --json-schema "{...}"
```

### Batch API for Overnight Work
```bash
# Cost-effective for non-blocking analysis
claude messages batch submit --file requests.jsonl
```

---

**Learn More:** Read full Domain 2 materials in START_HERE.md

**Next:** Domain 3 study guide
