# Domain 2: Tool Design & MCP Integration

**Exam weight:** 18%. The folder's legacy name is retained for compatibility.

## Core Rules

- Tool and parameter descriptions are routing instructions: explain purpose, use conditions, input format, and returned data.
- Use `tool_choice: auto` by default; use `any` only when an action is required; force a named tool for schema-shaped output.
- Use `is_error: false` for valid empty results and `true` only for a failed execution.
- MCP consists of a host, a client per server, and a server exposing tools, resources, or prompts.
- Use `stdio` for local processes, HTTP-based transport for shared or remote servers, and least-privilege tool scopes everywhere.

Read [Tool Fundamentals](./01-claude-md-config.md), then draft a well-described `lookup_order` tool and explain the difference between MCP tools, resources, and prompts.
