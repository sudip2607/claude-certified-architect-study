# Domain 2: Claude Code Configuration & Workflows

**Exam Weight:** 20% (High Priority)  
**Status:** 📋 Not Started

Configuration-driven productivity. Master CLAUDE.md, rules, skills, and CI/CD workflows.

---

## Learning Path

### Week 4: CLAUDE.md, Rules & Configuration

**Topics:**
- `CLAUDE.md` hierarchy (user, project, directory level)
- `@import` for modularity
- `.claude/rules/` with path-glob YAML frontmatter
- Slash commands (project vs personal)
- Skills with `context: fork`, allowed-tools, argument-hint

**Hands-On:** Create `.claude/` structure with:
- Root CLAUDE.md with universal standards
- Test rule using `**/*.test.tsx`
- API rule scoped to API paths
- `/review` slash command
- Codebase-analysis skill (non-destructive, fork context)

### Week 5: Plan Mode, Iteration & CI/CD

**Topics:**
- Plan mode for large/ambiguous changes
- Direct execution for focused work
- `-p` / `--print` for non-interactive CI
- `--output-format json` and `--json-schema`
- Independent reviewer sessions

**Hands-On:** Design a PR review pipeline
- Non-interactive execution
- Schema-constrained JSON output
- Prevent duplicate findings on reruns

---

## Quick Reference

| Need | Choose | Why |
|------|--------|-----|
| Shared team rule across many files | `.claude/rules/` + path glob | Version-controlled, DRY |
| Personal experiment | `~/.claude/CLAUDE.md` | User-level, doesn't affect team |
| Large structural change | Plan mode | Explore options before commit |
| Known, focused bug fix | Direct execution | No planning overhead |
| CI workflow (non-blocking) | Batch API | Cost-effective overnight |
| Pre-merge checks (blocking) | Sync API | Must block merge if fails |

---

**Next:** [Read domain-2 study guide](./02-claude-code-config/)

Progress auto-tracked from commits to this folder.
