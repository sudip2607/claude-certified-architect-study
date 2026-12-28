#!/usr/bin/env python3
"""Generate aligned practice banks and project briefs from the certification curriculum."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

TOPICS = {
    "1.1": ("Agent loop termination",
            "A tool request returns with stop_reason 'tool_use'. What should the application do?",
            ["Return the text block to the user", "Execute each tool and append matching tool results", "Parse prose for a completion phrase", "Start a new request with an empty history"],
            "B",
            "tool_use means execute requested tools, preserve history, and continue; end_turn ends the loop."),
    "1.2": ("Coordinator decomposition",
            "A coordinator assigns all of a broad research topic to a single visual-arts subtask. What is the root problem?",
            ["The synthesis agent failed", "Tool latency is excessive", "The coordinator decomposed the scope too narrowly", "The sources were not timestamped"],
            "C",
            "A successful specialist cannot compensate for work it was never assigned."),
    "1.3": ("Subagent handoff",
            "How should prior search findings reach a synthesis subagent?",
            ["Assume automatic parent-memory inheritance", "Include findings and source metadata explicitly in its task prompt", "Ask it to repeat all searches", "Use only a conversational summary"],
            "B",
            "Subagent context is isolated, so required facts and provenance must be passed explicitly."),
    "1.4": ("Deterministic prerequisites",
            "A refund must never run before verified identity. Which control is strongest?",
            ["A system-prompt reminder", "Three few-shot examples", "A prerequisite hook that blocks the refund call", "A confidence threshold"],
            "C",
            "A deterministic prerequisite prevents the action; prompting remains probabilistic."),
    "1.5": ("Tool interception",
            "Different MCP tools return Unix, ISO, and status-code values. What should normalize them?",
            ["A PostToolUse hook before model processing", "A longer user prompt", "A batch job", "A larger context window"],
            "A",
            "A PostToolUse hook consistently transforms heterogeneous tool results."),
    "1.6": ("Task decomposition",
            "Which review task best fits predictable prompt chaining?",
            ["Explore an unknown system and invent subtasks as evidence appears", "Analyze each file, then run a cross-file integration pass", "Choose any random investigation route", "Retry the same full review forever"],
            "B",
            "Known, sequential review stages fit chaining; open-ended investigation fits adaptive decomposition."),
    "1.7": ("Session strategy",
            "A resumed session depends on tool results for code that changed yesterday. What is safest?",
            ["Trust the old results", "Start fresh or inject a structured summary and request targeted re-analysis", "Fork without stating file changes", "Compact only the first paragraph"],
            "B",
            "Changed files can invalidate prior exploration, so state changes and stale evidence explicitly."),
    "2.1": ("Tool boundaries",
            "Two tools both have the description 'Analyze data'. What is the best first correction?",
            ["Add a routing classifier", "Clarify distinct names, inputs, examples, outputs, and use boundaries", "Give the agent every tool", "Increase max tokens"],
            "B",
            "Tool descriptions are the primary tool-selection interface and should remove overlap first."),
    "2.2": ("MCP error shape",
            "An MCP business policy rejects a refund. How should the tool report it?",
            ["Generic failure and retry indefinitely", "isError with non-retryable category and customer-friendly explanation", "Empty result marked successful", "Terminate the coordinator"],
            "B",
            "A structured non-retryable business error enables explanation or escalation without wasted retries."),
    "2.3": ("Tool distribution",
            "A synthesis agent needs simple date checks but not full web research. What is best?",
            ["Give it every research tool", "Give a narrow verify_fact tool and route deeper research to the coordinator", "Remove all tools", "Always force a search tool"],
            "B",
            "A scoped cross-role tool handles the common need without over-privileging the specialist."),
    "2.4": ("MCP scope",
            "A Jira MCP server must be shared with the whole team. Where should it be configured?",
            ["Only in ~/.claude.json on one laptop", "Project-scoped .mcp.json with an environment-expanded credential", "Inside generated output", "In a prompt comment"],
            "B",
            "Project scope is version controlled and shared; user scope is personal."),
    "2.5": ("Built-in tool choice",
            "You need every caller of a function across a codebase. Which tool should start the search?",
            ["Glob for a content symbol", "Grep for function usage", "Edit for a full-codebase scan", "Write for search"],
            "B",
            "Grep searches file contents; Glob searches paths."),
    "3.1": ("Configuration hierarchy",
            "A teammate does not receive a convention stored in ~/.claude/CLAUDE.md. Why?",
            ["User-level guidance is personal and unshared", "CLAUDE.md never loads", "The team has no MCP server", "Directory rules always override it"],
            "A",
            "User-level files are not distributed through repository version control."),
    "3.2": ("Skill isolation",
            "A verbose codebase-analysis skill should not pollute the main context. Which frontmatter helps?",
            ["context: fork", "argument-hint only", "a user-level command", "max_tokens in CLAUDE.md"],
            "A",
            "context: fork runs the skill in isolated sub-agent context."),
    "3.3": ("Path rules",
            "All test files, wherever located, need one convention. What is most maintainable?",
            ["One path-specific .claude/rules file using **/*.test.*", "Duplicate CLAUDE.md in every directory", "Rely on prose inference", "A manually invoked skill"],
            "A",
            "A glob-scoped rule applies by file type regardless of location."),
    "3.4": ("Plan mode",
            "A 45-file framework migration has several valid approaches. What should happen first?",
            ["Plan-mode exploration and design", "Directly edit the largest file", "Run batch processing", "Force a tool output schema"],
            "A",
            "Architectural, multi-file tradeoffs justify planning before implementation."),
    "3.5": ("Concrete examples",
            "A migration prompt is interpreted inconsistently despite detailed prose. What next step is best?",
            ["Add 2-3 concrete input/output examples", "Repeat the same paragraph", "Increase context arbitrarily", "Use sentiment analysis"],
            "A",
            "Examples make the intended transformation observable and reduce ambiguity."),
    "3.6": ("Headless CI",
            "Claude Code hangs in CI waiting for input. Which command property is required?",
            ["-p / --print non-interactive mode", "Interactive slash commands", "A batch flag", "A browser session"],
            "A",
            "Print mode processes the prompt and exits instead of waiting for interactive input."),
    "4.1": ("Review precision",
            "Which prompt best reduces false positives in a code review?",
            ["Be conservative", "Report reproducible bugs and security flaws; skip style and local patterns", "Only report high-confidence findings", "Review everything"],
            "B",
            "Specific report/skip categories outperform vague confidence qualifiers."),
    "4.2": ("Few-shot examples",
            "Detailed format rules still fail on ambiguous source layouts. What should be added?",
            ["2-4 targeted examples showing judgment and desired output", "A larger random document dump", "More model names", "A sentiment score"],
            "A",
            "Few-shot examples demonstrate ambiguous cases and exact output conventions."),
    "4.3": ("Structured output",
            "What does strict tool-use JSON Schema guarantee?",
            ["Factual correctness", "The output shape and JSON syntax, not semantic truth", "No validation is needed", "Tool execution on the server"],
            "B",
            "Schemas enforce shape; separate validation must check meaning, totals, and source grounding."),
    "4.4": ("Retry feedback",
            "An extraction fails because line items do not sum. What should the retry request include?",
            ["Only 'try again'", "Original source, failed output, and exact semantic validation error", "A new unrelated document", "No source context"],
            "B",
            "Specific feedback directs correction; the original source anchors it."),
    "4.5": ("Batch selection",
            "Which workload fits Message Batches best?",
            ["Blocking pre-merge checks", "An overnight technical-debt report", "Interactive multi-turn tool execution", "A live customer refund"],
            "B",
            "Batch is suitable for independent, latency-tolerant work, not blocking workflows."),
    "4.6": ("Independent review",
            "How should a 14-file generated pull request be reviewed?",
            ["One pass containing all files", "Per-file local passes plus a separate cross-file integration pass", "Only increase model size", "Ask the generating session to self-approve"],
            "B",
            "Focused passes reduce attention dilution and an integration pass checks cross-file flow."),
    "5.1": ("Fact preservation",
            "What protects exact dates and amounts during a long conversation?",
            ["Only progressive summaries", "A persistent structured case-facts block outside summarized history", "Delete all tool output", "Move them to prose endings"],
            "B",
            "Critical transactional facts should be retained separately from lossy summaries."),
    "5.2": ("Escalation trigger",
            "A customer explicitly asks for a human immediately. What should happen?",
            ["Complete investigation first", "Honor the request immediately", "Run sentiment analysis", "Ask for confidence score"],
            "B",
            "An explicit human request is a direct escalation trigger."),
    "5.3": ("Error propagation",
            "A web subagent exhausts retries. What should it send to the coordinator?",
            ["An empty set marked successful", "Structured failure type, attempted query, partial results, and alternatives", "Only 'unavailable'", "The exception and terminate everything"],
            "B",
            "Structured context enables the coordinator to retry differently, use partials, or annotate gaps."),
    "5.4": ("Crash recovery",
            "A multi-agent run must survive crashes during long exploration. Which design helps most?",
            ["Rely on model memory", "Export structured state and a coordinator manifest to a known location", "Remove all scratchpads", "Restart from no state"],
            "B",
            "A manifest lets the coordinator restore and re-inject agent state."),
    "5.5": ("Calibrated review",
            "Overall extraction accuracy is 97%, but one document type performs poorly. What should happen before automation?",
            ["Trust the aggregate score", "Measure by document type and field, then calibrate review routing", "Ignore high-confidence samples", "Require reviewers for all documents forever"],
            "B",
            "Segmented accuracy exposes subgroup failures hidden by aggregate metrics."),
    "5.6": ("Provenance conflict",
            "Two credible sources report different statistics. How should synthesis handle them?",
            ["Pick the larger value", "Preserve both with source attribution, dates, and conflict annotation", "Remove both citations", "Average without explanation"],
            "B",
            "Conflicts should remain visible with temporal and methodological context."),
}


def scenario_for(domain):
    return {
        "01": "You are building an agentic support or research workflow and must choose an architecture that remains reliable.",
        "02": "You are connecting an agent to tools and MCP services and must ensure correct selection and recovery.",
        "03": "You are configuring Claude Code for a team repository and an automated development workflow.",
        "04": "You are producing machine-readable extraction or review output that must remain accurate.",
        "05": "You are preserving critical information and reliability across a long or multi-agent workflow.",
    }[domain]


def variant(topic, objective, domain, variant_number):
    title, stem, options, answer, explanation = TOPICS[objective]
    if variant_number == 0:
        question = stem
    else:
        question = f"{stem} Choose the option that best reflects the v1.2 {title.lower()} rule."
        shift = (int(objective.replace(".", "")) + 1) % 4
        options = options[shift:] + options[:shift]
        answer_index = "ABCD".index(answer)
        answer = "ABCD"[(answer_index - shift) % 4]
    return {
        "question_number": 0,
        "objective": objective,
        "domain": domain,
        "type": "single-select",
        "scenario": scenario_for(domain),
        "question": question,
        "options": {letter: text for letter, text in zip("ABCD", options)},
        "correct_answer": answer,
        "explanation": explanation,
        "reference": f"v1.2 Objective {objective}",
    }


def objective_order():
    sys_path = str(ROOT / "scripts")
    import sys
    if sys_path not in sys.path:
        sys.path.insert(0, sys_path)
    from curriculum import CURRICULUM
    return CURRICULUM


def write_bank(directory, exam_name, questions, minutes):
    path = ROOT / "mock-exams" / directory
    path.mkdir(parents=True, exist_ok=True)
    for number, question in enumerate(questions, 1):
        question["question_number"] = number
    public_questions = [
        {key: value for key, value in question.items() if key not in {"correct_answer", "explanation"}}
        for question in questions
    ]
    payload = {
        "exam_name": directory,
        "total_questions": len(questions),
        "time_limit_minutes": minutes,
        "questions": public_questions,
    }
    key = [
        {
            "question_number": question["question_number"],
            "domain": question["domain"],
            "objective": question["objective"],
            "correct_answer": question["correct_answer"],
            "explanation": question["explanation"],
        }
        for question in questions
    ]
    (path / "questions.json").write_text(json.dumps(payload, indent=2) + "\n")
    (path / "answer_key.json").write_text(json.dumps(key, indent=2) + "\n")
    (path / "my_answers.json").write_text(json.dumps({"exam_name": exam_name, "your_answers": {}}, indent=2) + "\n")
    (path / "README.md").write_text(
        f"# {exam_name}\n\n- Questions: {len(questions)}\n- Time: {minutes} minutes\n"
        "- Every question is original study material tagged to a v1.2 objective.\n"
        "- Use the dashboard or score with `scripts/score_mock_exam.py`.\n"
    )


def generate_question_banks():
    entries = objective_order()
    full = [variant(topic := TOPICS[x["id"]], x["id"], x["domain"], v)
            for x in entries for v in range(2)]
    write_bank("mock-2-60q", "Full Objective-Coverage Mock", full, 120)

    starter = [variant(TOPICS[x["id"]], x["id"], x["domain"], 0)
               for x in entries if x["id"] in {"1.1", "2.1", "3.1", "4.1", "5.1"}]
    write_bank("objective-starter-5q", "Five-Domain Starter", starter, 10)

    objective_review = [variant(TOPICS[x["id"]], x["id"], x["domain"], 1) for x in entries]
    write_bank("objective-review-30q", "Objective-Level Review", objective_review, 60)

    sample_order = ["1.4", "2.1", "5.2", "3.2", "3.4", "3.3", "1.2", "5.3", "2.3", "3.6", "4.5", "4.6"]
    official_concepts = [variant(TOPICS[x], x, next(o["domain"] for o in entries if o["id"] == x), 0)
                         for x in sample_order]
    for question in official_concepts:
        question["scenario"] += " This item practices the concept demonstrated by the official guide's sample questions."
        question["reference"] = f"Official sample concept mapped to Objective {question['objective']}"
    write_bank("official-sample-concepts-12q", "Official Sample-Question Concept Drills", official_concepts, 25)


PROJECTS = {
    "project-1-customer-support": ("Customer Support Resolution Agent",
        ["Agent loop", "Tool boundaries", "Identity prerequisite", "Refund hook", "Structured MCP errors", "Human handoff", "Case-facts context"],
        ["A valid verified-customer refund completes", "Unverified refund is blocked", "Timeout retries locally then propagates context", "Explicit human request escalates immediately", "Handoff contains ID, cause, amount, and action"],
        ["1.1", "1.4", "1.5", "2.1", "2.2", "5.1", "5.2"]),
    "project-2-claude-code-workflow": ("Claude Code Developer Workflow",
        ["CLAUDE.md hierarchy", "Path rules", "Skill with fork/allowed-tools/argument-hint", "Project and personal MCP configuration", "Plan/direct classification"],
        ["A test rule loads by path", "Team instruction is version controlled", "Verbose skill output stays isolated", "Secrets use environment expansion", "Architecture task selects plan mode"],
        ["3.1", "3.2", "3.3", "3.4", "3.5"]),
    "project-3-research-agents": ("Multi-Agent Research System",
        ["Coordinator", "Dynamic delegation", "Parallel Task calls", "Explicit handoff", "Scoped tools", "Structured failures", "Claim-source mappings"],
        ["Subtopics cover broad scope", "Two subagents start in parallel", "Synthesis receives complete prior findings", "Timeout becomes recoverable context", "Conflicting values retain sources and dates"],
        ["1.2", "1.3", "1.6", "2.3", "5.3", "5.6"]),
    "project-4-developer-productivity": ("Developer Productivity Agent",
        ["Grep before Read", "Glob for test discovery", "Read/Edit/Write selection", "MCP integration", "Scratchpad", "Resume/fork strategy"],
        ["Find every caller with Grep", "Find all tests with Glob", "Edit failure falls back to Read plus Write", "Scratchpad survives context compaction", "Changed files trigger targeted re-analysis"],
        ["1.7", "2.4", "2.5", "5.4"]),
    "project-5-ci-review": ("Claude Code Continuous Integration",
        ["Non-interactive -p", "JSON Schema result", "Turn/spend limits", "REVIEW.md", "Independent review", "Per-file plus integration passes"],
        ["CI does not wait for input", "Run stops within limits", "Findings have file, issue, severity, fix", "Style-only noise is skipped", "Cross-file issue is caught separately"],
        ["3.6", "4.1", "4.4", "4.6"]),
    "project-6-structured-extraction": ("Structured Data Extraction",
        ["Tool-forced JSON Schema", "Nullable fields", "other plus detail", "Semantic total validation", "Retry feedback", "Batch decision", "Human review calibration"],
        ["Missing values become null", "Malformed totals trigger a precise retry", "Absent source data is not fabricated", "Blocking work stays synchronous", "Low-confidence fields route to review"],
        ["4.2", "4.3", "4.4", "4.5", "5.5", "5.6"]),
}


def generate_projects():
    root = ROOT / "projects"
    for directory, (name, components, checks, objectives) in PROJECTS.items():
        path = root / directory
        path.mkdir(parents=True, exist_ok=True)
        component_text = "\n".join(f"- [ ] {entry}" for entry in components)
        check_text = "\n".join(f"- [ ] {entry}" for entry in checks)
        objectives_text = ", ".join(objectives)
        (path / "README.md").write_text(f"""# {name}

## Goal

Implement or simulate this official exam scenario. The project is complete only when the acceptance checks can be demonstrated with saved traces, configuration, tests, or a clear architecture walkthrough.

## Prerequisite objectives

{objectives_text}

## Build components

{component_text}

## Acceptance checks

{check_text}

## Required evidence

1. Architecture diagram or written system map.
2. Input/output or configuration examples.
3. Failure trace for at least one error path.
4. One explicit tradeoff: selected design and rejected alternative.
5. A two-minute explanation from memory.

## Start from the v1.2 guide

Read the matching scenario on pages 3–5 and the related preparation exercise on pages 25–28. Use the dashboard objectives linked above for exact study pages and official references.

## Done when

Mark the project complete only after every build component and acceptance check is checked and all evidence is saved in this directory.
""")


if __name__ == "__main__":
    generate_question_banks()
    generate_projects()
    print("Generated three 60/30/5/12-question practice banks and six project briefs.")
