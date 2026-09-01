# Domain 4: Prompt Engineering & Structured Output

**Exam Weight:** 20% | **Status:** Study materials

> **Tutorial alignment:** This folder retains its legacy name, but it now represents Prompt Engineering & Structured Output. An explicit rule is stronger than a vague qualifier, and a tool-forced schema guarantees shape, never factual correctness.

## Tutorial Core

| Scenario | Correct response |
|---|---|
| Inconsistent judgment | Replace vague phrasing with explicit, enumerable criteria. |
| Ambiguous edge cases | Add targeted few-shot examples. |
| Strict machine-readable output | Force a named schema-defined tool and validate semantics separately. |
| Fact absent from the source | Improve retrieval or return unknown; do not retry to manufacture data. |
| Large, stable repeated prompt prefix | Use prompt caching. |
| Bulk, independent, non-urgent work | Consider Batch API; never use it for live multi-turn interaction. |

---

## Tool Design Fundamentals

### 1. Tool Purpose (Think First!)

**Poor tool design:**
```python
def do_everything(query: str):
    """Do everything a user might need"""
    # Tries to search, analyze, validate, format - all in one
    # Claude doesn't know which step to use
```

**Good tool design:**
```python
def search_documents(query: str) -> list:
    """Search knowledge base for documents matching query."""
    # Single responsibility
    # Clear purpose
    # Clear output format

def analyze_sentiment(text: str) -> dict:
    """Analyze sentiment of text."""
    # Single responsibility
    # Returns structured data
```

**Rule:** One tool = one job

### 2. Tool Description (The Prompt)

```python
client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=1024,
    tools=[{
        "name": "get_weather",
        "description": "Get current weather for a location. Returns temperature, conditions, and forecast.",
        "input_schema": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": "City name or coordinates (e.g., 'San Francisco' or '37.7749,-122.4194')"
                },
                "unit": {
                    "type": "string",
                    "enum": ["celsius", "fahrenheit"],
                    "description": "Temperature unit (default: fahrenheit)"
                }
            },
            "required": ["location"]
        }
    }],
    messages=[{"role": "user", "content": "What's the weather in SF?"}]
)
```

**Best practices:**
- Description is Claude's "instruction manual" for the tool
- Be specific about what tool does
- Field descriptions must be clear
- Enum values for constrained inputs

### 3. Tool Response Format

```python
# Tool executes successfully
tool_result = {
    "status": "success",
    "temperature": 72,
    "conditions": "Sunny",
    "forecast": ["Sunny", "Partly Cloudy"],
    "timestamp": "2024-01-15T10:30:00Z"
}

# Tool executes with error
tool_result = {
    "status": "error",
    "error_code": "location_not_found",
    "message": "Location 'XYZ123' not found in database",
    "suggestion": "Try providing a valid city name or coordinates"
}
```

**Why structured responses:**
- Claude can react appropriately to success/failure
- Clear error messages let Claude suggest fixes
- Timestamp helps with caching/freshness

---

## Model Context Protocol (MCP)

### What is MCP?

MCP = standardized way for Claude to access tools, data, and services.

```
Claude                  MCP Server
  │                         │
  ├─→ "I need weather"  ─→  │
  │                         ├─ Connects to weather API
  │                         ├─ Formats response
  │   ← "72°F, Sunny"  ←───┤
  │
  ├─→ "Search docs"    ─→  │
  │                         ├─ Queries database
  │   ← Results        ←───┤
```

### MCP Configuration

```yaml
# Claude Desktop config (~/.claude/model_context_protocol.json)
{
  "mcpServers": {
    "weather": {
      "command": "python",
      "args": ["./servers/weather_server.py"],
      "env": {
        "WEATHER_API_KEY": "..."
      }
    },
    "docs": {
      "command": "node",
      "args": ["./servers/docs_server.js"]
    }
  }
}
```

### Common MCP Servers

| Server | Purpose |
|--------|---------|
| filesystem | Read/write files safely |
| database | Query databases |
| api-connector | Call REST APIs |
| search | Full-text search over docs |
| git | Version control operations |

---

## Tool Output Patterns

### Pattern 1: Success + Error Handling

```python
def process_payment(amount: float, customer_id: str) -> dict:
    try:
        # Validate input
        if amount < 0:
            return {
                "status": "error",
                "error_type": "validation",
                "message": "Amount cannot be negative",
                "action": "Use absolute value"
            }
        
        # Process
        result = charge_customer(customer_id, amount)
        
        return {
            "status": "success",
            "transaction_id": result.id,
            "amount": amount,
            "timestamp": result.timestamp
        }
    
    except PaymentError as e:
        return {
            "status": "error",
            "error_type": "payment_failed",
            "message": str(e),
            "action": "Contact payment provider"
        }
```

### Pattern 2: Paginated Results

```python
def search_documents(query: str, page: int = 1, limit: int = 10) -> dict:
    results = db.search(query)
    total = len(results)
    
    return {
        "status": "success",
        "query": query,
        "results": results[(page-1)*limit : page*limit],
        "pagination": {
            "current_page": page,
            "total_pages": (total + limit - 1) // limit,
            "total_results": total
        }
    }
```

**Why:** Prevents huge responses, lets Claude request "next page"

### Pattern 3: Async Operations

```python
def start_data_export(dataset_id: str) -> dict:
    """Start async export. Claude can check status later."""
    
    job_id = queue_export_job(dataset_id)
    
    return {
        "status": "accepted",
        "message": "Export queued",
        "job_id": job_id,
        "check_status_with": "get_export_status(job_id)"
    }

def get_export_status(job_id: str) -> dict:
    """Check status of async export."""
    
    job = get_job(job_id)
    
    return {
        "status": job.status,  # "queued", "running", "complete", "failed"
        "progress_percent": job.progress,
        "result_url": job.result_url if job.status == "complete" else None
    }
```

**Why:** Large operations don't block Claude

---

## Decision Tree: Tool vs Built-in

```
Can Claude do this with built-in abilities?
├─ YES (reading context, reasoning) → No tool needed
└─ NO (accessing external data) → Need tool

Do you need real-time data?
├─ NO (static files) → Use claude.dev filesystem
└─ YES (APIs, DBs) → Use MCP server
```

---

**Learn More:** Full tool design patterns in START_HERE.md

**Next:** Domain 5 study guide
