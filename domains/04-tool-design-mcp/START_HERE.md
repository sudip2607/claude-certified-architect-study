# Domain 4: Prompt Engineering & Structured Output

**Exam Weight:** 20% (High Priority)  
**Status:** 📋 Not Started

**Folder note:** This legacy folder name is retained for compatibility. The tutorial content here covers explicit criteria, few-shot examples for ambiguous cases, tool-forced structured output, validation limits, prompt caching, and Batch API trade-offs.

---

## Learning Path

### Week 3: MCP Tools & Effective Design

**Topics:**
- MCP tools vs resources
- Tool descriptions as primary driver of selection
- Scope tools narrowly by agent role
- Overlapping names & vague descriptions cause misrouting
- Error response design: isError, errorCategory, isRetryable, alternatives

**Hands-On:** Design 4 customer-support tools
- `get_customer` — Identify and verify
- `lookup_order` — Retrieve order by ID
- `process_refund` — Verify-then-refund only
- `escalate_to_human` — Structured handoff

For each tool, write:
- Clear inputs/outputs
- Example user requests
- "Use when" and "Do NOT use when" boundaries
- Error response examples

Create confusing test prompts; refine descriptions until routing is unambiguous.

### Week 3 (Cont): MCP Configuration

**Topics:**
- `.mcp.json` project-level config
- `~/.claude.json` user-level config
- Environment-variable credential expansion
- Tool choice modes (auto, any, forced)

**Hands-On:** Set up MCP server configuration
- Project-level `.mcp.json`
- Tool boundary testing
- Error categorization
- Retry logic

---

## Critical Distinction

| Concept | Meaning | Example |
|---------|---------|---------|
| **Tool** | Performs an action; returns result | `process_refund` |
| **Resource** | Provides data; read-only catalog | `customer_database` |
| **Tool description quality** | Directly impacts tool selection accuracy | Vague → wrong tool; Clear → right tool |
| **Error response** | Structured failure info for agent recovery | `isError: true, errorCategory: "validation", isRetryable: false` |

---

**Next:** [Read domain-4 study guide](./04-tool-design-mcp/)

Progress auto-tracked from exercises and project implementations.
