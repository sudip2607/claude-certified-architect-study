# Domain 3: Claude Code Configuration & Workflows

**Canonical tutorial domain:** 20% of the exam. This folder retains its original path for compatibility.

## What You Need To Know

- `CLAUDE.md` is durable project memory for commands, conventions, module boundaries, and known gotchas. It can be layered by directory.
- Project configuration travels with the repository: `.claude/` and `.mcp.json`. Personal configuration lives under `~/.claude/` or `~/.claude.json` and is not committed.
- `allowedTools`, deny-lists, and hooks are deterministic host-enforced controls; use project scope for team-wide security boundaries.
- Use `context: fork` to isolate noisy subagent work and return only a summary to the parent context.
- Headless `-p` invocation, scoped permissions, timeouts, and machine-checkable results make Claude Code usable in CI/CD.
- Choose the Claude Agent SDK for custom agent products that need loop, tools, permissions, hooks, and subagent infrastructure.

## Learning Path

1. Read [Claude Code Configuration](./01-techniques.md).
2. Sketch a project `CLAUDE.md`, `.mcp.json`, and `.claude/settings.json` boundary.
3. Design a read-only PR-review CI command with a timeout and structured result.

## Recall Check

Given a shared ticketing server, name its configuration file. Given a personal calendar server, name its configuration file and explain why.
