# Domain 2: Tool Design & MCP Integration

**Exam weight:** 18%
**Legacy file name:** The path is retained for compatibility; this lesson covers tools and MCP, not `CLAUDE.md`.

## 1. Design tools so Claude selects correctly

A useful tool definition states:

- its single responsibility;
- when to use it;
- when not to use it;
- input formats and examples;
- output shape;
- edge cases.

Example:

```json
{
  "name": "lookup_order",
  "description": "Retrieve an order by its exact order ID. Use for order status, line items, amounts, and delivery details. Do not use names or email addresses to identify a customer.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "order_id": {
        "type": "string",
        "description": "Exact order ID such as ORD-12345"
      }
    },
    "required": ["order_id"]
  }
}
```

If two tools overlap, improve the names and descriptions first. Add routing infrastructure only if clear interfaces still fail.

## 2. Scope tools by role

Give each agent only the tools relevant to its role.

| Agent | Appropriate tools |
|---|---|
| Search agent | Web search and URL fetch |
| Document agent | Read and document extraction |
| Synthesis agent | Structured fact-verification tool, if needed |
| Support agent | Customer/order lookup and approved actions |

A synthesis agent should not receive every web and administrative tool. A broad tool set reduces selection reliability.

## 3. Choose `tool_choice` deliberately

| Configuration | Meaning | Use |
|---|---|---|
| `auto` | Claude may answer without a tool | Normal conversation and optional tools |
| `any` | Claude must call one available tool | A tool result is required, but several schemas are valid |
| Named/forced tool | Claude must call this exact tool | A required extraction schema or mandated first step |

For a required sequence, forcing one tool is not a complete ordering guarantee. Application code or a hook must enforce subsequent prerequisites.

## 4. Return recoverable errors

MCP tool execution errors should use `isError: true` and actionable details.

```json
{
  "isError": true,
  "errorCategory": "transient",
  "isRetryable": true,
  "attemptedAction": "lookup_order",
  "message": "Order service timed out",
  "partialResults": []
}
```

Distinguish:

| Outcome | Meaning | Action |
|---|---|---|
| Transient error | Temporary timeout/service failure | Retry locally |
| Validation error | Invalid input | Correct parameters; usually do not retry unchanged |
| Permission error | Caller cannot access the action | Escalate or request permission |
| Business error | Valid request rejected by policy | Explain or escalate; do not retry |
| Valid empty result | Query succeeded and found nothing | Report no match; do not label as an error |

## 5. Understand MCP

MCP standardizes access to:

- **tools:** actions a model can request;
- **resources:** readable context or catalogs;
- **prompts:** reusable workflows.

Use a resource for a catalog of available issues, documents, or schemas when the agent should discover what exists without repeatedly calling action tools.

## 6. Configure MCP in Claude Code

- Project/shared server: project-root `.mcp.json`
- Personal/experimental server: `~/.claude.json`
- Credentials: environment-variable expansion, not committed secrets

Example shape:

```json
{
  "mcpServers": {
    "company-api": {
      "command": "node",
      "args": ["./servers/company-api.js"],
      "env": {
        "API_TOKEN": "${COMPANY_API_TOKEN}"
      }
    }
  }
}
```

Configured MCP tools are discovered when the client connects and can be available alongside one another.

## 7. Choose built-in tools correctly

| Tool | Use for |
|---|---|
| Grep | Search file contents |
| Glob | Find paths by filename or extension pattern |
| Read | Load file content |
| Edit | Make a targeted replacement with a unique anchor |
| Write | Create or replace a complete file |
| Bash | Execute commands or tests |

## Hands-on output

Create four tools:

1. `get_customer`
2. `lookup_order`
3. `process_refund`
4. `escalate_to_human`

For each, define purpose, boundaries, input schema, output shape, and error examples. Then test ten ambiguous prompts and record which tool was selected.
