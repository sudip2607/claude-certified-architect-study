# Domain 5: Context Management & Reliability Patterns

**Exam Weight:** 15% | **Status:** Study materials

---

## Context Window Fundamentals

### Context = Token Budget

Each Claude model has fixed token limit:

```
claude-3-5-sonnet-20241022:
- Input: 200,000 tokens
- Output: 4,096 tokens
- Total budget: 204,096 tokens

Example:
- User prompt: 500 tokens
- Context/documents: 50,000 tokens
- Conversation history: 20,000 tokens
- Response available: ~133,596 tokens
```

**Never assume unlimited context.** Plan your token budget.

### Context Provenance

**Principle:** Know where every piece of context came from.

```python
# GOOD: Tracked provenance
context = {
    "system_prompt": {
        "source": "project/.claude/rules/api.md",
        "version": "1.2",
        "tokens": 200
    },
    "user_code": {
        "source": "src/api/handler.ts",
        "line_range": "42-85",
        "tokens": 150
    },
    "conversation": {
        "messages": 5,
        "tokens": 800
    },
    "total_tokens_used": 1150,
    "available": 198850
}

# BAD: No tracking
"Here's some context... maybe from a file, maybe from history..."
# Can't debug, can't optimize, can't explain to user
```

**Why track provenance?**
- Debug strange behaviors
- Explain decisions to users
- Optimize token usage
- Ensure consistency

---

## Escalation & Reliability

### Pattern: Escalation to Human

**When to escalate:**
- Tool/API fails multiple times
- High-stakes decision (payment, deletion)
- Confidence score drops below threshold
- Context/token budget exhausted

```python
def process_with_escalation(user_request: str):
    """Process request, escalate if needed."""
    
    max_retries = 3
    confidence_threshold = 0.8
    
    for attempt in range(max_retries):
        try:
            response = claude.run(user_request)
            confidence = response.metadata.get("confidence", 0.5)
            
            if confidence >= confidence_threshold:
                return response
            else:
                # Low confidence, retry
                continue
        
        except ToolError as e:
            if attempt == max_retries - 1:
                # Last attempt failed, escalate
                return {
                    "status": "escalate_to_human",
                    "reason": f"Tool failed after {max_retries} attempts",
                    "error": str(e),
                    "ticket_id": create_support_ticket(user_request, e)
                }
```

### Escalation Response Format

```json
{
    "status": "escalate_to_human",
    "reason": "High-value transaction requires approval",
    "context": {
        "user_id": "USER_123",
        "amount": 50000,
        "decision_made": "Process $50K refund",
        "confidence": 0.72
    },
    "ticket_id": "TICKET_20240115_001",
    "required_approval": {
        "role": "manager",
        "reason": "Transactions over $10K need manager approval"
    }
}
```

---

## Context Optimization Techniques

### Technique 1: Chunking (Split Large Documents)

```python
def process_large_document(document_path: str):
    """Split document into chunks for processing."""
    
    chunks = chunk_document(document_path, max_tokens=5000)
    
    findings = []
    
    for i, chunk in enumerate(chunks):
        # Process each chunk separately (fresh context per chunk)
        result = claude.analyze(chunk)
        findings.append(result)
    
    # Combine findings
    combined = combine_findings(findings)
    
    return combined
```

**Why:** Each chunk gets fresh context window, no waste

### Technique 2: Progressive Enrichment

```python
def research_with_progressive_enrichment(topic: str):
    """Add context progressively only when needed."""
    
    # Start minimal
    initial_response = claude.ask(topic)
    
    if "need more details" in initial_response:
        # Add context only if needed
        detailed_info = fetch_related_docs(topic)
        enriched_response = claude.ask(
            f"{topic}\n\nAdditional context:\n{detailed_info}"
        )
        return enriched_response
    
    return initial_response
```

**Why:** Don't waste tokens on context user doesn't need

### Technique 3: Caching for Repeated Context

```python
# OpenAI-style cache headers for repeated context
client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=1024,
    system=[
        {
            "type": "text",
            "text": "You are a code reviewer. Always be thorough.",
        },
        {
            "type": "text",
            "text": large_codebase_context,
            "cache_control": {"type": "ephemeral"}  # Cache this block
        }
    ],
    messages=[
        {"role": "user", "content": "Review this function..."}
    ]
)
```

**Benefit:** 10% cheaper API cost, faster response for repeated context

---

## Reliability Patterns

### Pattern 1: Retry with Backoff

```python
import time

def call_with_retry(func, max_retries=3, backoff=2):
    """Call function with exponential backoff retry."""
    
    for attempt in range(max_retries):
        try:
            return func()
        except TransientError:
            if attempt == max_retries - 1:
                raise
            
            wait_time = backoff ** attempt  # 2^0=1, 2^1=2, 2^2=4 seconds
            print(f"Retry in {wait_time}s...")
            time.sleep(wait_time)
```

**Use for:** API rate limits, temporary failures

### Pattern 2: Graceful Degradation

```python
def get_user_profile(user_id: str):
    """Get profile, gracefully degrade if some data unavailable."""
    
    profile = {}
    
    try:
        profile["basic"] = fetch_basic_info(user_id)
    except Exception as e:
        return {"error": "Cannot fetch basic info", "user_id": user_id}
    
    try:
        profile["preferences"] = fetch_preferences(user_id)
    except Exception:
        profile["preferences"] = None  # Degrade gracefully
    
    try:
        profile["history"] = fetch_history(user_id)
    except Exception:
        profile["history"] = None  # Degrade gracefully
    
    return profile
```

**Effect:** Partial data > complete failure

### Pattern 3: Circuit Breaker (Fail Fast)

```python
class CircuitBreaker:
    def __init__(self, failure_threshold=5, timeout=60):
        self.failure_count = 0
        self.failure_threshold = failure_threshold
        self.timeout = timeout
        self.last_failure_time = None
    
    def call(self, func):
        # If circuit is "open" (failed too much), fail fast
        if self.failure_count >= self.failure_threshold:
            if time.time() - self.last_failure_time < self.timeout:
                raise CircuitBreakerOpen("Service unavailable, try again later")
        
        try:
            result = func()
            self.failure_count = 0  # Reset on success
            return result
        except Exception as e:
            self.failure_count += 1
            self.last_failure_time = time.time()
            raise

# Usage
breaker = CircuitBreaker()
try:
    result = breaker.call(lambda: call_flaky_api())
except CircuitBreakerOpen:
    # Service is down, don't keep trying
    return cached_response
```

**Effect:** Don't hammer failing services, give them time to recover

---

## Confidence Scoring

### When to Include Confidence

```python
response = {
    "answer": "The API endpoint is at /api/v1/users",
    "confidence": 0.95,  # Very sure (seen in code)
    "confidence_factors": {
        "seen_in_codebase": True,
        "multiple_references": True,
        "recent_commit": True
    }
}

# vs. lower confidence
response = {
    "answer": "The API endpoint might be at /api/v2/customers",
    "confidence": 0.4,  # Low confidence (guessing)
    "confidence_factors": {
        "seen_in_code": False,
        "inferred_from_pattern": True,
        "multiple_references": False
    }
}
```

**Decision rule:** If confidence < 0.7, recommend verification or escalation

---

## Decision Tree: Reliability Strategy

```
Is this a critical operation?
├─ YES (payment, deletion) → Escalate + require approval
└─ NO (suggestion, analysis) → Proceed with confidence check

Could this fail?
├─ YES (API call) → Retry with backoff
└─ NO (local compute) → Proceed

Is some data more important than complete data?
├─ YES → Graceful degradation
└─ NO → Fail if any piece missing
```

---

**Learn More:** Full patterns in START_HERE.md

**Next:** Take mock exam or practice exercises
