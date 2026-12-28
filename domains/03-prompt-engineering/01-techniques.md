# Domain 3: Claude Code Configuration & Workflows

**Exam weight:** 20%
**Legacy file name:** The path is retained for compatibility; this lesson covers Claude Code, not prompt-engineering examples.

## 1. Choose the correct configuration scope

| Requirement | Correct location |
|---|---|
| Durable team instructions | Project-root `CLAUDE.md` or `.claude/CLAUDE.md` |
| Personal preferences | `~/.claude/CLAUDE.md` |
| Directory conventions | `subdirectory/CLAUDE.md` |
| Reusable topic rules | `.claude/rules/` |
| Shared MCP server | Project-root `.mcp.json` |
| Personal MCP server | `~/.claude.json` |
| Team commands | `.claude/commands/` |
| Personal commands | `~/.claude/commands/` |
| Team skills | `.claude/skills/` |
| Personal skill variant | `~/.claude/skills/` |

Use project scope when teammates must receive the configuration through version control.

## 2. Keep instructions modular

Use `@import` to include relevant standards without copying them into every `CLAUDE.md`.

Use path-scoped rule frontmatter for conventions that apply by file type:

```md
---
paths:
  - "**/*.test.tsx"
---

Use descriptive test names and cover error cases.
```

Path rules are better than directory-level `CLAUDE.md` files when the same convention applies across many directories.

## 3. Distinguish instruction, permission, and hook

| Need | Mechanism |
|---|---|
| Preference or style | `CLAUDE.md` / rule |
| Prohibition or approval boundary | settings permission rule |
| Action that must run at a lifecycle event | hook |

A prompt instruction is not a compliance guarantee. Use a `PreToolUse` hook to block a prohibited operation. Use `PostToolUse` for validation or normalization after a tool runs.

## 4. Configure skills

Relevant skill frontmatter includes:

```md
---
context: fork
allowed-tools: Read, Grep, Glob
argument-hint: "<file-pattern>"
---
```

- `context: fork` isolates noisy or exploratory output.
- `allowed-tools` restricts tool access.
- `argument-hint` tells the user what input is required.

Use a skill for an on-demand workflow; use `CLAUDE.md` for universal, always-loaded standards.

## 5. Choose plan mode or direct execution

Use **plan mode** for:

- architecture decisions;
- migrations;
- broad, multi-file changes;
- tasks with several valid approaches.

Use **direct execution** for:

- a clear single-file fix;
- a small validation check;
- a well-understood, low-risk edit.

An Explore subagent can isolate verbose discovery and return a summary.

## 6. Improve progressively

For ambiguous output:

1. provide 2–3 concrete input/output examples;
2. write tests first;
3. share specific failures;
4. use an interview to expose unanticipated design considerations.

Bundle interacting issues into one message. Fix independent problems sequentially when their failures are unrelated.

## 7. Run Claude Code in CI

Use:

- `-p` / `--print` for non-interactive execution;
- `--output-format json` and `--json-schema` for machine-readable findings;
- `--max-turns` and `--max-budget-usd` for bounded runs;
- `--system-prompt` to replace the default prompt;
- `--append-system-prompt` to extend it;
- `REVIEW.md` for repository-specific code-review instructions.

Use an independent review instance rather than asking the session that generated the code to review its own work.

## Hands-on output

Create a sample repository containing:

- root `CLAUDE.md`;
- path-scoped test rule;
- one forked skill;
- `.mcp.json` using an environment variable;
- one blocking hook;
- a bounded headless review command;
- `REVIEW.md`.
