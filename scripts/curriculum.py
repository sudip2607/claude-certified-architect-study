"""Canonical v1.2 curriculum sequence for the learning dashboard."""

DOMAINS = [
    {"id": "01", "directory": "01-agentic-architecture", "name": "Agentic Architecture & Orchestration", "weight": 27},
    {"id": "02", "directory": "02-claude-code-config", "name": "Tool Design & MCP Integration", "weight": 18},
    {"id": "03", "directory": "03-prompt-engineering", "name": "Claude Code Configuration & Workflows", "weight": 20},
    {"id": "04", "directory": "04-tool-design-mcp", "name": "Prompt Engineering & Structured Output", "weight": 20},
    {"id": "05", "directory": "05-context-management", "name": "Context Management & Reliability", "weight": 15},
]


def item(domain, objective, title, pages, reference, practice, lesson):
    return {
        "id": objective,
        "domain": domain,
        "title": title,
        "guide_pages": pages,
        "reference": reference,
        "reference_url": REFERENCE_URLS[reference],
        "practice": practice,
        "lesson": lesson,
    }


REFERENCE_URLS = {
    "Tool use loop": "https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works",
    "Tool-using tutorial": "https://platform.claude.com/docs/en/agents-and-tools/tool-use/build-a-tool-using-agent",
    "Multiagent orchestration": "https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration",
    "Agent sessions": "https://platform.claude.com/docs/en/managed-agents/sessions",
    "Claude Code": "https://code.claude.com/docs/en/features-overview",
    "Claude permissions": "https://code.claude.com/docs/en/agent-sdk/permissions",
    "MCP tools": "https://modelcontextprotocol.io/specification/2025-11-25/server/tools",
    "MCP specification": "https://modelcontextprotocol.io/specification/2026-07-28",
    "Built-in tools": "https://platform.claude.com/docs/en/managed-agents/tools",
    "Claude platform docs": "https://platform.claude.com/docs/en/docs",
}

CURRICULUM = [
    item("01", "1.1", "Design and implement agentic loops", "5", "Tool use loop", "Trace tool_use -> tool result -> end_turn.", "01-agentic-loop-fundamentals.md"),
    item("01", "1.2", "Orchestrate coordinator and subagent systems", "5-6", "Multiagent orchestration", "Draw a hub-and-spoke research system.", "02-multi-agent-systems.md"),
    item("01", "1.3", "Configure subagent invocation, context, and spawning", "6-7", "Multiagent orchestration", "Write an explicit handoff payload and parallel delegation design.", "02-multi-agent-systems.md"),
    item("01", "1.4", "Implement enforcement and handoff patterns", "7", "Claude Code", "Block a refund until customer identity is verified.", "01-agentic-loop-fundamentals.md"),
    item("01", "1.5", "Apply hooks for interception and normalization", "7-8", "Claude Code", "Pseudocode PreToolUse and PostToolUse hooks.", "01-agentic-loop-fundamentals.md"),
    item("01", "1.6", "Select task decomposition strategies", "8", "Multiagent orchestration", "Compare prompt chaining and adaptive decomposition.", "02-multi-agent-systems.md"),
    item("01", "1.7", "Manage sessions, resumption, and forking", "8-9", "Agent sessions", "Choose resume, fork, or fresh session for three cases.", "02-multi-agent-systems.md"),

    item("02", "2.1", "Design effective tool interfaces", "9", "MCP tools", "Rewrite two overlapping tools with clear boundaries.", "01-claude-md-config.md"),
    item("02", "2.2", "Return structured MCP errors", "9-10", "MCP tools", "Create retryable, validation, permission, and business errors.", "01-claude-md-config.md"),
    item("02", "2.3", "Distribute tools and configure tool choice", "10-11", "Tool-using tutorial", "Build an agent-tool permission matrix.", "01-claude-md-config.md"),
    item("02", "2.4", "Integrate MCP servers and resources", "11", "MCP specification", "Create project .mcp.json and one resource catalog.", "01-claude-md-config.md"),
    item("02", "2.5", "Apply built-in Read, Write, Edit, Bash, Grep, and Glob tools", "11-12", "Built-in tools", "Map ten development tasks to the correct built-in tool.", "01-claude-md-config.md"),

    item("03", "3.1", "Configure CLAUDE.md hierarchy and modular rules", "12-13", "Claude Code", "Create user, project, directory, and path-specific examples.", "01-techniques.md"),
    item("03", "3.2", "Create commands and skills", "13", "Claude Code", "Create a skill with fork, allowed-tools, and argument-hint.", "01-techniques.md"),
    item("03", "3.3", "Apply path-specific rules", "13-14", "Claude Code", "Create rules for src/api and all test files.", "01-techniques.md"),
    item("03", "3.4", "Choose plan mode or direct execution", "14-15", "Claude Code", "Classify ten tasks and justify plan/direct.", "01-techniques.md"),
    item("03", "3.5", "Apply iterative refinement", "15", "Claude Code", "Use concrete examples, tests, and the interview pattern.", "01-techniques.md"),
    item("03", "3.6", "Integrate Claude Code into CI/CD", "15-16", "Claude Code", "Build a bounded headless review command and JSON schema.", "01-techniques.md"),

    item("04", "4.1", "Write explicit precision criteria", "16-17", "Claude Code", "Create report, skip, and severity criteria.", "01-tool-fundamentals.md"),
    item("04", "4.2", "Use focused few-shot prompts", "17", "Claude platform docs", "Write four examples for ambiguous judgments.", "01-tool-fundamentals.md"),
    item("04", "4.3", "Enforce structured output with tools and schemas", "17-18", "Tool use loop", "Design required, nullable, enum, and other-detail fields.", "01-tool-fundamentals.md"),
    item("04", "4.4", "Implement validation, retry, and feedback", "18-19", "Tool-using tutorial", "Retry with original input, failed output, and exact error.", "01-tool-fundamentals.md"),
    item("04", "4.5", "Choose efficient batch processing", "19-20", "Claude platform docs", "Decide sync versus batch and calculate SLA risk.", "01-tool-fundamentals.md"),
    item("04", "4.6", "Design independent and multi-pass reviews", "20", "Claude Code", "Compare a full review with per-file plus integration passes.", "01-tool-fundamentals.md"),

    item("05", "5.1", "Preserve critical context", "20-21", "Tool use loop", "Create a case-facts block and trim a verbose tool response.", "01-context-patterns.md"),
    item("05", "5.2", "Design escalation and ambiguity resolution", "21-22", "Claude platform docs", "Build an escalation tree for requests, policy gaps, and ambiguity.", "01-context-patterns.md"),
    item("05", "5.3", "Propagate multi-agent errors", "22", "MCP tools", "Trace a timeout separately from a valid empty result.", "01-context-patterns.md"),
    item("05", "5.4", "Manage large-codebase exploration context", "22-23", "Agent sessions", "Create a scratchpad and crash-recovery manifest.", "01-context-patterns.md"),
    item("05", "5.5", "Calibrate confidence and human review", "23-24", "Claude platform docs", "Create field-level review-routing and sampling rules.", "01-context-patterns.md"),
    item("05", "5.6", "Preserve provenance and handle uncertainty", "24", "Multiagent orchestration", "Produce a report with sources, dates, conflicts, and gaps.", "01-context-patterns.md"),
]

OBJECTIVE_DETAILS = {
    "1.1": {
        "summary": "Build the loop around the model's structured stop reason, not around prose or arbitrary counters.",
        "know": ["tool_use means execute requested tools and append matching tool results", "end_turn means return the completed response", "Claude chooses the next tool from context; the model does not execute the tool itself"],
        "skills": ["Preserve the complete conversation history between calls", "Return every tool result with the matching tool-use identifier", "Reject prose parsing as a termination strategy"],
        "trap": "An assistant text block is not proof that the workflow is finished; inspect stop_reason.",
        "check": "Given a response containing tool_use, show the next request including the tool result.",
    },
    "1.2": {
        "summary": "Use a coordinator as the hub for task decomposition, delegation, aggregation, errors, and quality control.",
        "know": ["Subagents have isolated context", "The coordinator decides which specialists are needed", "Overly narrow decomposition can miss entire topic areas"],
        "skills": ["Partition scope without duplication", "Route inter-agent communication through the coordinator", "Re-delegate when synthesis reveals coverage gaps"],
        "trap": "A successful subagent task can still produce an incomplete overall answer if the coordinator assigned too narrow a scope.",
        "check": "Explain why a broad topic produced detailed but incomplete coverage.",
    },
    "1.3": {
        "summary": "Subagent invocation requires the Task capability and explicit, structured context.",
        "know": ["Subagents do not automatically inherit parent history", "Agent definitions constrain descriptions, prompts, and tools", "Parallel Task calls can run in one coordinator response"],
        "skills": ["Pass prior findings in the prompt", "Separate claim content from source metadata", "Allow Task only when delegation is intended"],
        "trap": "Assuming shared memory between parent and subagent creates silent missing-context failures.",
        "check": "Write a synthesis handoff containing all facts, citations, dates, and unresolved questions.",
    },
    "1.4": {
        "summary": "Use deterministic gates and structured handoffs for workflows whose order or policy must not be violated.",
        "know": ["Prompts provide guidance but cannot guarantee sequence", "Prerequisite gates can block downstream actions", "Escalation handoff must summarize facts absent from the transcript"],
        "skills": ["Block process_refund until a verified customer ID exists", "Split multi-concern requests into distinct investigations", "Provide customer ID, root cause, amount, and recommendation to a human"],
        "trap": "Prompting 'always verify first' is not sufficient for a financially sensitive action.",
        "check": "Trace a blocked refund attempt and the structured human handoff.",
    },
    "1.5": {
        "summary": "Hooks provide deterministic interception and normalization around tool execution.",
        "know": ["Pre-tool interception can deny or redirect an action", "Post-tool hooks can normalize heterogeneous results", "Hooks are appropriate when a rule must always apply"],
        "skills": ["Normalize timestamps and status formats before model reasoning", "Block refunds above a threshold", "Redirect policy violations to human escalation"],
        "trap": "Using a hook to rewrite final prose is usually less appropriate than using it for a deterministic boundary.",
        "check": "Show one blocked outgoing call and one normalized incoming result.",
    },
    "1.6": {
        "summary": "Choose fixed chaining for predictable stages and adaptive decomposition for investigation-shaped work.",
        "know": ["Prompt chaining is suitable for known review stages", "Adaptive plans evolve with discoveries", "Large reviews benefit from per-file plus integration passes"],
        "skills": ["Create a local analysis then cross-file integration workflow", "Generate new subtasks from intermediate evidence", "Avoid arbitrary narrowing of open-ended investigations"],
        "trap": "A fixed pipeline is safe only when the sequence is genuinely predictable.",
        "check": "Select sequential or adaptive for three different tasks and justify each.",
    },
    "1.7": {
        "summary": "Resume valid context, fork divergent work, and start fresh when prior tool findings are stale.",
        "know": ["Named resumption continues a prior session", "Forking preserves a shared baseline for independent branches", "Changed files can invalidate prior exploration"],
        "skills": ["Tell resumed sessions exactly which files changed", "Choose fresh context plus a structured summary when results are stale", "Fork alternative refactoring or testing strategies"],
        "trap": "Resuming stale tool output is not equivalent to preserving trustworthy state.",
        "check": "Classify five continuation cases as resume, fork, or fresh session.",
    },
    "2.1": {
        "summary": "Tool descriptions are routing instructions and should define precise boundaries before prompting tricks are added.",
        "know": ["Minimal descriptions cause misrouting among similar tools", "Descriptions should include input formats, examples, edge cases, and output", "System-prompt keywords can unintentionally influence selection"],
        "skills": ["Differentiate lookup_customer from lookup_order", "Split generic tools by purpose", "Review prompts for keyword collisions"],
        "trap": "Adding few-shot routing examples does not repair two poorly described overlapping tools.",
        "check": "Resolve ten ambiguous prompts by rewriting tool descriptions, not model prose.",
    },
    "2.2": {
        "summary": "Structured errors let the agent choose a proportionate recovery strategy.",
        "know": ["MCP uses isError for tool execution failures", "Transient, validation, business, and permission failures are different", "A valid empty result is not a failure"],
        "skills": ["Return category, retryability, description, partial results, and attempted action", "Retry transient failures locally", "Propagate unrecoverable errors with what was attempted"],
        "trap": "Generic 'operation failed' hides whether retry, correction, explanation, or escalation is appropriate.",
        "check": "Choose a recovery for each of five error categories.",
    },
    "2.3": {
        "summary": "Limit each agent to role-relevant tools and use tool_choice to express required action constraints.",
        "know": ["Too many tools lower selection reliability", "Cross-role tools should be narrow and justified", "auto, any, and forced selection express different guarantees"],
        "skills": ["Scope tools by agent specialization", "Use any when at least one tool must run", "Force a named extraction tool before later enrichment"],
        "trap": "Giving a synthesis agent every search tool solves access problems by creating misuse and selection problems.",
        "check": "Build a least-privilege matrix for coordinator and three specialists.",
    },
    "2.4": {
        "summary": "Configure shared MCP servers at project scope, personal servers at user scope, and use resources for discoverable context.",
        "know": [".mcp.json is shared project configuration", "~/.claude.json is personal configuration", "Environment-variable expansion avoids committed secrets", "Resources can expose catalogs without exploratory tool calls"],
        "skills": ["Write an .mcp.json reference with environment variables", "Describe community versus custom server tradeoffs", "Expose schemas, issues, or documentation as resources"],
        "trap": "Putting a team MCP credential or server in user-only configuration makes teammates inconsistent.",
        "check": "Configure one shared server and one personal server without a secret in Git.",
    },
    "2.5": {
        "summary": "Choose built-in tools by operation: content search, path search, full-file I/O, targeted edit, and command execution.",
        "know": ["Grep searches content; Glob searches paths", "Read/Write operate on full content; Edit replaces a unique target", "Incremental exploration is safer than reading every file"],
        "skills": ["Find callers with Grep before reading implementations", "Use Glob for test-file patterns", "Fall back from failed Edit to Read plus Write"],
        "trap": "Using Glob to search function-body text is a file-pattern/content-tool mismatch.",
        "check": "Map ten common codebase tasks to exactly one first tool.",
    },
    "3.1": {
        "summary": "Load durable standards from the correct hierarchy and enforce stronger requirements outside prompts when needed.",
        "know": ["User, project, and directory CLAUDE.md scopes differ", ".claude/rules provides topic modularity", "@import includes external guidance", "Permissions and hooks enforce rather than request"],
        "skills": ["Diagnose why a teammate did not receive a user-only rule", "Split a monolithic CLAUDE.md", "Use /memory to inspect loaded guidance"],
        "trap": "A preference belongs in instructions; a mandatory prohibition belongs in permissions or hooks.",
        "check": "Choose CLAUDE.md, rule, permission, or hook for eight requirements.",
    },
    "3.2": {
        "summary": "Use commands and skills as on-demand workflows, with scope and isolation chosen deliberately.",
        "know": ["Project commands are version controlled; user commands are personal", "Skills use SKILL.md", "context: fork isolates output", "Personal variants should have different names"],
        "skills": ["Create a shared command", "Restrict a skill with allowed-tools", "Use argument-hint for required inputs"],
        "trap": "Putting universal team standards only in a manually invoked skill makes them non-deterministically absent.",
        "check": "Create one command and one forked skill with constrained tools.",
    },
    "3.3": {
        "summary": "Path-specific rules load conventions only for matching files, reducing irrelevant context.",
        "know": ["rules files can use YAML paths glob patterns", "Rules apply across directories by file type", "Conditional loading reduces token use"],
        "skills": ["Write patterns for terraform/**/* and **/*.test.tsx", "Choose path rules over repeated subdirectory CLAUDE.md files"],
        "trap": "Directory-only files are cumbersome when the same convention spans many locations.",
        "check": "Design one rule that covers every test file in a repository.",
    },
    "3.4": {
        "summary": "Plan before committing to broad architectural work; execute directly when scope and solution are clear.",
        "know": ["Plan mode supports complex multi-file exploration and tradeoffs", "Direct execution suits simple, bounded changes", "Explore isolates verbose discovery"],
        "skills": ["Select plan for a 45-file migration", "Select direct for a one-line validation fix", "Plan then implement in phases"],
        "trap": "Switching to plan mode only after complexity is already obvious is avoidable rework.",
        "check": "Classify ten tasks and state the risk avoided by the selected mode.",
    },
    "3.5": {
        "summary": "Improve ambiguous work with concrete examples, tests, and questions rather than repeated vague instructions.",
        "know": ["Input/output examples clarify transformations", "Test-driven iteration converts failures into specific feedback", "The interview pattern uncovers hidden requirements"],
        "skills": ["Provide 2-3 examples for inconsistent behavior", "Fix interacting issues together", "Fix independent issues sequentially"],
        "trap": "Repeating a prose requirement without examples often preserves the same ambiguity.",
        "check": "Provide examples, an edge-case test, and one interview question for an unclear task.",
    },
    "3.6": {
        "summary": "Automate Claude Code with bounded, structured, independent CI runs.",
        "know": ["-p enables non-interactive execution", "--json-schema constrains structured output", "Independent instances review generated code more effectively", "--max-turns and --max-budget-usd limit runs"],
        "skills": ["Create a JSON PR-review command", "Append prior findings to avoid duplicates", "Use REVIEW.md for review-only rules"],
        "trap": "Running an unbounded interactive Claude Code session in CI can hang or spend unexpectedly.",
        "check": "Write a command that exits, stays within a budget, and emits valid JSON.",
    },
    "4.1": {
        "summary": "Precision comes from enumerable issue categories and concrete severity criteria.",
        "know": ["Specific criteria outperform 'be conservative'", "High false-positive categories damage trust", "Criteria should define report and skip categories"],
        "skills": ["Describe bug, security, style, and uncertainty boundaries", "Temporarily disable noisy categories", "Give severity examples"],
        "trap": "Self-reported confidence is not a substitute for defining what is reportable.",
        "check": "Classify eight findings as report, skip, or needs-evidence.",
    },
    "4.2": {
        "summary": "Few-shot examples make ambiguous judgments and exact output formats observable.",
        "know": ["2-4 targeted examples are often sufficient", "Examples demonstrate ambiguous-case reasoning", "Examples can generalize beyond pre-listed cases"],
        "skills": ["Select examples near the decision boundary", "Show correct format and rationale", "Cover diverse source layouts"],
        "trap": "Many similar examples teach repetition but not ambiguity or generalization.",
        "check": "Create four examples that differ in source layout and judgment boundary.",
    },
    "4.3": {
        "summary": "Tool use plus JSON Schema guarantees structured shape, while semantic accuracy still needs validation.",
        "know": ["auto may return text; any must call some tool; forced selects one named tool", "Strict schemas eliminate syntax errors, not wrong values", "Nullable fields prevent fabrication when source data is absent"],
        "skills": ["Choose required versus optional fields", "Use unclear and other plus detail patterns", "Normalize formats in prompts"],
        "trap": "Making every extraction field required encourages hallucination when the source lacks information.",
        "check": "Process documents with missing and ambiguous fields without fabrication.",
    },
    "4.4": {
        "summary": "Correct structural errors by returning specific validation feedback; stop retrying when the source lacks the fact.",
        "know": ["Semantic errors differ from schema-syntax errors", "Feedback should contain the failed extraction and exact failure", "Retries cannot retrieve absent source facts"],
        "skills": ["Implement retry-with-error-feedback", "Track detected_pattern for false-positive analysis", "Check totals and conflicts"],
        "trap": "Repeated retries on missing information waste cost and pressure hallucination.",
        "check": "Separate five errors into retryable, requires retrieval, and escalate-to-human.",
    },
    "4.5": {
        "summary": "Use Message Batches for latency-tolerant independent work and synchronous APIs for blocking flows.",
        "know": ["Batch is lower cost and can take up to 24 hours", "Batch has no guaranteed latency SLA", "custom_id correlates responses", "A batch request cannot run a multi-turn tool loop"],
        "skills": ["Match workload to SLA", "Submit frequently enough for the required completion window", "Resubmit only failed custom IDs"],
        "trap": "A pre-merge check must remain synchronous even if batch saves money.",
        "check": "Choose sync or batch for ten workflows and calculate a worst-case SLA.",
    },
    "4.6": {
        "summary": "Use fresh review context and focused passes for large or important reviews.",
        "know": ["The generating session retains its own reasoning bias", "Independent reviewers see subtler errors", "Per-file plus integration passes reduce attention dilution"],
        "skills": ["Review code in a fresh instance", "Run local and cross-file analysis separately", "Route verification work with calibrated evidence"],
        "trap": "A larger context window does not guarantee equal attention across every file.",
        "check": "Design review stages for a fourteen-file pull request.",
    },
    "5.1": {
        "summary": "Preserve exact critical facts outside compressed history and trim context according to relevance.",
        "know": ["Summaries lose dates, amounts, and exact expectations", "Position effects can hide middle findings", "Tool outputs and tool definitions consume context"],
        "skills": ["Maintain a case-facts block", "Trim tool responses to relevant fields", "Place key summaries before detailed aggregated results"],
        "trap": "Progressive summaries should never be the only copy of transactional facts.",
        "check": "Compress a 40-field response while retaining all return-relevant facts.",
    },
    "5.2": {
        "summary": "Escalate on explicit human requests, policy gaps, or inability to progress—not sentiment or model confidence.",
        "know": ["Explicit human demand takes priority", "Frustration may be acknowledged before resolving a supported issue", "Multiple matches require clarification"],
        "skills": ["Write explicit escalation examples", "Ask for additional identifiers", "Recognize policy silence as a policy gap"],
        "trap": "Confidence scores and negative sentiment are weak proxies for actual case complexity.",
        "check": "Decide resolve, clarify, or escalate for ten support cases.",
    },
    "5.3": {
        "summary": "Propagate structured failure context so the coordinator can recover intelligently without hiding errors.",
        "know": ["Distinguish access failure from valid empty result", "Generic statuses remove recovery choices", "Subagents should attempt local transient recovery"],
        "skills": ["Return failure type, attempted query, partial data, and alternatives", "Continue with annotated coverage gaps", "Do not suppress errors or terminate on the first failure"],
        "trap": "Returning an empty result marked successful is as harmful as terminating the whole workflow.",
        "check": "Write coordinator recovery decisions for three timeout contexts.",
    },
    "5.4": {
        "summary": "Persist discoveries and state so long exploration sessions can compact, resume, or recover from failure.",
        "know": ["Extended context degrades specificity", "Scratchpads preserve key findings", "Delegation isolates verbose exploration", "Structured manifests enable crash recovery"],
        "skills": ["Record findings in a known file", "Inject phase summaries into later subagents", "Load a manifest on resume and use /compact"],
        "trap": "A resumed agent cannot reliably reconstruct findings that were never persisted outside volatile context.",
        "check": "Simulate a crash and recover the coordinator from a manifest.",
    },
    "5.5": {
        "summary": "Calibrate human review by field and document segment instead of trusting one aggregate accuracy metric.",
        "know": ["Overall accuracy can hide weak subgroups", "Stratified random sampling detects novel errors", "Confidence must be calibrated using labeled data"],
        "skills": ["Measure by document type and field", "Route low-confidence or contradictory cases to humans", "Continuously sample high-confidence extractions"],
        "trap": "97% overall accuracy does not prove every form type or field is safe to automate.",
        "check": "Build a review policy and sampling plan for three document segments.",
    },
    "5.6": {
        "summary": "Preserve claim-source mappings, dates, conflicts, and methodology through synthesis.",
        "know": ["Summarization can disconnect claims from sources", "Conflicting credible statistics should remain annotated", "Publication and collection dates explain temporal differences"],
        "skills": ["Preserve URLs, documents, page excerpts, and dates", "Separate established and contested findings", "Annotate coverage gaps"],
        "trap": "Choosing one statistic arbitrarily destroys uncertainty and provenance.",
        "check": "Synthesize two conflicting sources without erasing either source or date.",
    },
}

SCENARIOS = [
    {"id": 1, "name": "Customer Support Resolution Agent", "summary": "Resolve ambiguous returns, billing disputes, and account issues while knowing when to escalate.", "domains": ["01", "02", "05"], "practice": "Build get_customer, lookup_order, process_refund, and escalate_to_human with prerequisite enforcement."},
    {"id": 2, "name": "Code Generation with Claude Code", "summary": "Use team configuration, commands, skills, and plan mode for development work.", "domains": ["03", "05"], "practice": "Create project instructions, commands, rules, and classify plan versus direct tasks."},
    {"id": 3, "name": "Multi-Agent Research System", "summary": "Coordinate search, analysis, synthesis, and report generation with citations.", "domains": ["01", "02", "05"], "practice": "Implement parallel delegation, explicit context, structured errors, and conflict annotation."},
    {"id": 4, "name": "Developer Productivity with Claude", "summary": "Explore unfamiliar codebases and automate repetitive engineering tasks.", "domains": ["02", "03", "01"], "practice": "Use built-in tools and MCP, then persist a concise codebase map."},
    {"id": 5, "name": "Claude Code for Continuous Integration", "summary": "Run bounded code reviews and test generation on pull requests.", "domains": ["03", "04"], "practice": "Use headless JSON output, independent review, and per-file plus integration passes."},
    {"id": 6, "name": "Structured Data Extraction", "summary": "Extract validated structured data from varied documents without fabrication.", "domains": ["04", "05"], "practice": "Use nullable schemas, semantic validation, retry, batch strategy, and human review."},
]

PREPARATION_EXERCISES = [
    {"id": 1, "name": "Build a Multi-Tool Agent with Escalation Logic", "page": "25-26", "objectives": ["1.1", "1.4", "1.5", "2.1", "2.2", "5.1"], "output": "Support agent with differentiated tools, structured errors, enforcement hook, and multi-concern handling."},
    {"id": 2, "name": "Configure Claude Code for a Team Workflow", "page": "26-27", "objectives": ["2.4", "3.1", "3.2", "3.3", "3.4"], "output": "Repository configuration with CLAUDE.md, scoped rules, skill, project MCP, personal MCP, and mode tests."},
    {"id": 3, "name": "Build a Structured Data Extraction Pipeline", "page": "27", "objectives": ["4.3", "4.4", "4.5", "5.5"], "output": "Schema extraction, retry loop, few-shot cases, batch failure strategy, and human review routing."},
    {"id": 4, "name": "Design and Debug a Multi-Agent Research Pipeline", "page": "27-28", "objectives": ["1.2", "1.3", "2.3", "5.3", "5.6"], "output": "Coordinator, parallel subagents, source metadata, error context, conflict preservation, and coverage gaps."},
]

EXAM_REFERENCE = {
    "format": [
        {"label": "Exam code", "value": "CCAR-F"},
        {"label": "Questions", "value": "60 scenario-based multiple-choice items"},
        {"label": "Structure", "value": "4 scenarios selected from 6"},
        {"label": "Time", "value": "120 minutes"},
        {"label": "Passing score", "value": "Scaled 720 on a 100-1,000 scale"},
        {"label": "Delivery", "value": "Online proctor or test center"},
        {"label": "Credential validity", "value": "12 months"},
    ],
    "in_scope": [
        "Agent loops and stop reasons",
        "Coordinator/subagent orchestration",
        "Explicit context passing and recovery manifests",
        "Tool interfaces, MCP tools/resources, and server scoping",
        "Structured errors and escalation",
        "CLAUDE.md, rules, hooks, permissions, skills, commands, and CI controls",
        "Plan mode, iterative refinement, and independent review",
        "Tool-forced JSON schemas, few-shot prompting, and retry validation",
        "Batch appropriateness and custom IDs",
        "Context trimming, factual persistence, provenance, and human review",
    ],
    "out_of_scope": [
        "Fine-tuning and custom model training",
        "API billing/account implementation",
        "Language/framework implementation details beyond tools and schemas",
        "MCP hosting infrastructure and networking",
        "Model internals, training methods, weights, and Constitutional AI",
        "Embeddings/vector database internals",
        "Computer use, vision, and streaming implementation",
        "Rate-limit and pricing calculations",
        "OAuth and API key rotation internals",
        "Cloud-provider-specific architecture",
        "Tokenization algorithms and detailed performance benchmarking",
    ],
    "policies": [
        "Review the official guide and current Pearson/Anthropic policy before exam day.",
        "Identification must match registration; check Section 12 for timing and update rules.",
        "Accommodation requests require approval before scheduling.",
        "No-show, cancellation, rescheduling, retake, privacy, appeal, and conduct rules are in Sections 11-16.",
        "Do not rely on this dashboard as the final authority for logistics or policy changes.",
    ],
}


def curriculum_payload(progress):
    completed = set(progress.get("completed_objectives", []))
    groups = []
    index = 0
    for domain in DOMAINS:
        objectives = []
        for objective in CURRICULUM:
            if objective["domain"] != domain["id"]:
                continue
            index += 1
            objectives.append({
                **objective,
                **OBJECTIVE_DETAILS[objective["id"]],
                "sequence": index,
                "complete": objective["id"] in completed,
            })
        groups.append({**domain, "objectives": objectives})
    return {
        "domains": groups,
        "objectives": [{**objective, **OBJECTIVE_DETAILS[objective["id"]], "sequence": i, "complete": objective["id"] in completed}
                       for i, objective in enumerate(CURRICULUM, start=1)],
        "scenarios": SCENARIOS,
        "preparation_exercises": PREPARATION_EXERCISES,
        "exam_reference": EXAM_REFERENCE,
        "completed": len(completed),
        "total": len(CURRICULUM),
    }
