# Claude Certified Architect – Foundations: Exam Study Plan

**Exam:** Saturday, 27 February 2027, afternoon
**Plan start:** Sunday, 27 December 2026
**Study load:** 1 hour Monday–Friday, 2 hours Saturday–Sunday
**Planned study before exam day:** 79 hours
**Primary source:** *Claude Certified Architect – Foundations Exam Guide, v1.2*

# MacBook setup for the hands-on labs

## Recommended minimum: install these

You need only one programming language. This plan uses **TypeScript on Node.js**, because the same JavaScript ecosystem covers the Claude API, Claude Agent SDK, MCP server, Claude Code configuration, and schema validation.

| Install | Needed for | How to confirm |
|---|---|---|
| macOS 13 or newer | Supported Claude Code environment | `sw_vers` |
| Git | saving labs, creating commits, CI-style examples | `git --version` |
| VS Code | editing code and Markdown | `code --version` |
| Claude Code CLI | Domain 3 labs, skills, rules, hooks, plan mode, headless CI | `claude --version` and `claude doctor` |
| Node.js 20 or newer | running all TypeScript/JavaScript labs | `node --version` |
| npm | installing project packages | `npm --version` |
| Anthropic Console account and API key | running real Claude API/Agent SDK calls | keep `ANTHROPIC_API_KEY` in your shell environment |

## Recommended setup commands

Run these in Terminal and follow any sign-in or permission prompt:

```bash
# Confirm the Mac's built-in Git first
git --version

# Install Claude Code using Anthropic's current native installer
curl -fsSL https://claude.ai/install.sh | bash

# Open a new Terminal after installation
claude --version
claude doctor
```

If Node.js is missing, install Node.js 20+ and npm through the official Node installer or Homebrew:

```bash
brew install node
node --version
npm --version
```

Use the native Claude Code installer when possible. If you later choose npm installation, it requires Node.js and is installed with:

```bash
npm install -g @anthropic-ai/claude-code@latest
```

Do not install both methods unless you are deliberately troubleshooting.

## Create one lab project

Use a single project instead of reinstalling software for every week:

```bash
cd "/Users/sudipsen/Documents/Visual Studio_All Work/Claude Learning"
mkdir claude-cert-labs
cd claude-cert-labs
npm init -y
npm install @anthropic-ai/sdk @anthropic-ai/claude-agent-sdk @modelcontextprotocol/server @modelcontextprotocol/client zod
npm install -D typescript tsx @types/node
npx tsc --init
```

What each package is for:

| Package | Plain-English purpose | Exam topic |
|---|---|---|
| `@anthropic-ai/sdk` | Direct Messages API calls, tools, and structured responses | Domains 1 and 4 |
| `@anthropic-ai/claude-agent-sdk` | Agent loops, subagents, hooks, sessions, and structured agent workflows | Domain 1 |
| `@modelcontextprotocol/server` | Exposing your own MCP tools/resources | Domain 2 |
| `@modelcontextprotocol/client` | Connecting to and testing an MCP server | Domain 2 |
| `zod` | Easy TypeScript schema validation | Domain 4 |
| `typescript`, `tsx`, `@types/node` | Development and execution of TypeScript files | All labs |

If package installation changes because the official SDK evolves, use the version shown by the official package documentation rather than continuing with an older copied command.

## API key setup

The Claude Code sign-in and the Claude API are separate from this plan's code.

For API and Agent SDK projects, create an Anthropic API key in the Console, then place it only in your current shell:

```bash
export ANTHROPIC_API_KEY='your-key'
```

Rules:

- Never paste the key into source code.
- Never commit it to Git.
- Add `.env` to `.gitignore`.
- Set a small spending limit in the Console.
- Use low `max_tokens` and a lower-cost model for repetitive labs.
- Keep CI examples simulated or use `--max-budget-usd` when actually executing Claude Code.

To keep one value across terminal sessions, put it in a macOS Keychain-backed secret workflow or a local shell profile you do not commit. Do not write real secrets into the study documents.

## Tools you do not need

Do not spend time installing these unless a later lab truly needs them:

- Python, pip, or a Python SDK — optional because you chose TypeScript;
- Docker or Kubernetes — MCP hosting infrastructure is out of scope;
- a database — use JSON files or in-memory arrays;
- cloud accounts such as AWS/Azure/GCP — explicitly out of scope;
- Postman — use a TypeScript test script;
- VS Code extensions beyond normal TypeScript support;
- Terraform, web frameworks, or a browser-automation stack.

## Optional but useful later

Install these only if your day-to-day workflow benefits:

- `jq` for reading JSON output: `brew install jq`
- TypeScript and ESLint VS Code extensions
- MCP Inspector for visually testing an MCP server

None of the optional tools is required to understand or pass the exam.

## One-time verification checklist

Complete this once before Week 1:

```bash
git --version
node --version
npm --version
claude --version
claude doctor
```

Also verify:

- `claude` can start in a test project and ask you to sign in;
- `npm` can run a small TypeScript file;
- `ANTHROPIC_API_KEY` exists in the shell without printing it:

```bash
test -n "$ANTHROPIC_API_KEY" && echo "API key configured" || echo "API key missing"
```

## If an exercise does not need a real model call

You can practice most design questions without API spend by creating:

- fake tool responses;
- a fake `stop_reason` sequence;
- structured JSON files;
- test traces showing retry or escalation;
- diagrams of hooks and agents.

Use real Claude calls only for final verification of one representative lab in each domain.

# Start here: an absolute-beginner explanation

## What is this certification testing?

You are not being tested on memorizing Claude commands. You are being tested on whether you can design a system correctly.

Most exam questions follow this pattern:

> A company built something with Claude. It is unreliable, expensive, insecure, slow, or gives incorrect results. Which change is the best next step, and why?

Your job is to select the best:

- **architecture**: how the system is arranged;
- **tool**: which capability Claude should use;
- **enforcement**: prompt guidance or a rule that guarantees compliance;
- **context strategy**: what information Claude receives and keeps;
- **recovery strategy**: retry, escalate, continue with partial results, or stop;
- **Claude Code workflow**: how a development team safely configures and automates Claude.

You do **not** need to memorize an entire Claude implementation.

## First understand the four things you will study

| Thing | Plain-English meaning | Everyday example | What you must learn for the exam | Why it matters |
|---|---|---|---|---|
| **Claude API** | The basic connection between your software and Claude. Your application sends messages and receives responses. | Your app sends an invoice image or text to Claude. | Messages, conversation history, tools, `stop_reason`, structured JSON output, and batch requests. | This is the foundation: it explains what is sent to Claude and what comes back. |
| **Claude Agent SDK** | Software that helps you build an AI agent that can reason, call tools repeatedly, delegate work, and resume sessions. | A support agent checks identity, looks up an order, processes a refund, or escalates. | Agent loop, subagents, `Task`, hooks, permissions, session resume/fork, isolated context. | The largest exam domain is about designing agent workflows reliably. |
| **Claude Code** | Claude running inside a software-development project to read, edit, test, and review code. | A team uses Claude to fix a bug, prepare a pull request review, or create tests. | `CLAUDE.md`, skills, rules, plan mode, hooks, MCP setup, CI/headless runs, review controls. | The exam asks how teams configure and automate development workflows safely. |
| **MCP (Model Context Protocol)** | A standard connection that lets Claude use external tools and read external resources. | Claude connects to Jira, GitHub, a database, or a company API through an MCP server. | Tool descriptions, input/output schemas, resources, structured errors, and project/user scope. | Good MCP design determines whether Claude selects the right tool and recovers from failures. |

### How the four pieces fit together

```text
Your application or development workflow
        |
        v
Claude Agent SDK / Claude Code
        |
        |--- uses Claude API to send messages
        |--- uses MCP to reach external systems
        |--- uses tools to perform real actions
        v
Claude receives a tool result, reasons again, and finishes or calls another tool
```

Think of it this way:

- **API** = the communication channel.
- **Agent SDK** = the engine that runs a multi-step task.
- **Claude Code** = the development-tool version of an agentic workflow.
- **MCP** = the standard plug that connects external systems.

## Five concepts that make the exam understandable

### 1. A tool is an action

A tool is a function Claude can ask your software to run.

Examples:

- `get_customer`
- `lookup_order`
- `process_refund`
- `search_web`

Claude does **not** run your refund system itself. It sends a structured request such as:

```json
{"tool":"process_refund","order_id":"12345","amount":80}
```

Your application checks the request, performs the action, and sends a result back.

**Exam connection:** Domain 2 tests whether your tool names, descriptions, schemas, permissions, and errors are clear.

### 2. An agent is a tool loop

A basic agent follows this cycle:

1. Send the request to Claude.
2. Claude may request a tool.
3. Your code runs the tool.
4. Send the result back to Claude.
5. Repeat until Claude finishes.

If `stop_reason` is `tool_use`, continue the loop.
If `stop_reason` is `end_turn`, the task is complete.

**Exam connection:** Objectives 1.1 and 2.3. You should build one tiny working version.

### 3. An instruction is not the same as enforcement

Instruction:

> “Never issue a refund before verifying the customer.”

This is useful but not guaranteed.

Enforcement:

```text
If verified_customer_id is absent, block process_refund.
```

This always applies.

**Exam rule:** Use a prompt for a preference. Use hooks, permissions, prerequisites, or code validation when compliance must be guaranteed.

### 4. Context is the information Claude receives

Claude needs relevant information, but too much unfiltered information consumes the context window and causes details to be missed.

Bad:

```text
Paste a complete 40-field order record and a long transcript every turn.
```

Better:

```text
Customer ID: 44
Order ID: 12345
Order total: $80
Return status: eligible
Customer preference: refund
```

**Exam rule:** Keep exact critical facts separately, trim verbose tool output, and pass context explicitly between agents.

### 5. Structured output is data with a defined shape

Bad goal:

> Return the customer details as text.

Better goal:

```json
{
  "customer_name": "string",
  "order_id": "string",
  "refund_eligible": true,
  "reason": "string or null"
}
```

**Exam connection:** Tool use plus JSON Schema guarantees the shape. Validation checks whether the values make sense. A schema cannot by itself guarantee semantic truth.

## What exactly must you study?

Only these five domain areas:

| Domain | In beginner language | Weight | Your priority |
|---|---|---:|---|
| 1. Agentic Architecture & Orchestration | How agents make multi-step decisions, divide work, and use hooks | 27% | Highest |
| 2. Tool Design & MCP Integration | How Claude chooses and uses external tools | 18% | High |
| 3. Claude Code Configuration & Workflows | How teams configure Claude for development and CI | 20% | High |
| 4. Prompt Engineering & Structured Output | How to get reliable, validated output | 20% | High |
| 5. Context Management & Reliability | What information Claude receives and how failures are handled | 15% | Medium-high |

The weight is important: spend roughly:

- **21 hours** on Domain 1;
- **14 hours** on Domain 2;
- **16 hours** on Domain 3;
- **16 hours** on Domain 4;
- **12 hours** on Domain 5.

## What exactly must you practice?

You need only five main hands-on projects:

### Project A: A customer-support agent

Use these tools:

1. `get_customer`
2. `lookup_order`
3. `process_refund`
4. `escalate_to_human`

Practice:

- the agentic loop;
- tool selection;
- structured errors;
- verification before refund;
- human escalation;
- saving the important facts;
- handoff summaries.

This one project covers much of Domains 1, 2, and 5.

### Project B: A research coordinator

Use these agents:

1. coordinator
2. web-search subagent
3. document-analysis subagent
4. synthesis subagent

Practice:

- coordinator/subagent design;
- explicit context passing;
- parallel delegation;
- local error recovery;
- partial results;
- source attribution;
- conflicting information;
- coverage gaps.

### Project C: A Claude Code project

Create:

- `CLAUDE.md`
- `.claude/rules/`
- one skill
- one MCP configuration
- one hook
- one CI review command

Practice:

- project instructions;
- path-specific instructions;
- plan mode versus direct execution;
- permissions and enforcement;
- headless execution;
- JSON review output;
- turn and budget limits.

### Project D: A structured extraction system

Give Claude an unstructured invoice and require output with:

- optional fields;
- nullable fields;
- enums;
- `other` plus detail;
- totals that can be checked.

Practice:

- JSON Schema output;
- `tool_choice`;
- semantic validation;
- retry with a specific validation error;
- batch processing;
- confidence-based human review.

### Project E: A code-review pipeline

Review a pull request by:

1. reviewing each file separately;
2. reviewing cross-file integration;
3. producing structured findings;
4. skipping style-only comments;
5. running in a fresh Claude session.

Practice false-positive reduction, severity criteria, independent review, CI controls, and multi-pass analysis.

## The simplest learning order

Do not begin with all five products at once. Follow this order:

1. **Learn the API message/tool loop**
   Understand how Claude requests and receives a tool result.
2. **Build Project A: support agent**
   This makes tools, agents, hooks, errors, and escalation concrete.
3. **Learn MCP**
   Replace the local tool definitions with properly described external tools.
4. **Learn multi-agent orchestration**
   Build Project B from the working single-agent pattern.
5. **Learn Claude Code configuration**
   Apply the same agent ideas to development projects.
6. **Learn structured output and validation**
   Build Project D.
7. **Add CI and multi-pass review**
   Build Project E.
8. **Practice scenario questions and mocks**
   Turn knowledge into exam decisions.

## How to know you are ready for a topic

You are ready when you can answer all three:

1. **What is it?** Explain it in one sentence.
2. **When is it used?** Give one appropriate scenario.
3. **Why is it better?** Reject at least one common wrong alternative.

Example:

> **Hook:** Code that runs when a lifecycle event or tool call occurs.
> **Use:** Block a refund above a permitted amount.
> **Why:** A hook guarantees enforcement; a prompt only asks the model to comply.

## What not to study deeply

The guide explicitly excludes:

- Claude model-training internals;
- fine-tuning;
- authentication and billing implementation;
- MCP hosting infrastructure;
- OAuth and key rotation;
- specific cloud-provider configuration;
- rate-limit pricing;
- deep tokenization algorithms;
- streaming implementation;
- vision and computer-use implementation;
- detailed implementation of a specific programming language.

If a topic is not in the five domains or the in-scope checklist on pages 40–41, do not spend study time on it.

## Your first three beginner sessions

Start with these even if the later detailed schedule has more technical wording:

| Session | Study | Practice | Finish when |
|---|---|---|---|
| 1. 27 Dec | Read PDF pages 1–5. Learn the four-product map above. | Write one sentence describing API, SDK, Code, and MCP. | You can explain how they differ without notes. |
| 2. 28 Dec | Read PDF page 5 and the tool-use reference linked in Objective 1.1. | Draw the loop: request → tool call → tool result → another request → finish. | Your diagram contains `tool_use` and `end_turn`. |
| 3. 29 Dec | Read PDF page 7 and Objective 1.4. | Draw a refund flow with a verification gate and human escalation. | You can explain prompt guidance versus guaranteed enforcement. |

## The simple exam question formula

When a question looks complicated, ask:

1. What is broken: **tool selection, workflow, output, context, or enforcement?**
2. Does the requirement need a **guarantee**?
3. Is the answer a **small root-cause fix** or unnecessary extra infrastructure?
4. Is the workflow **blocking/real-time** or **latency-tolerant/batch**?
5. Which option directly matches the relevant task statement?

After answering, explain in one sentence:

> “This is best because it fixes ___ at the ___ layer, while the alternatives only ___.”

## How to use this plan in 60 seconds

For each weekday:

1. Find the date in **Daily plan**.
2. Find its objective number in the **Exact reference map** below.
3. Open only the listed PDF page and official reference.
4. Build or write the listed proof.
5. Complete 3–5 questions and log the result.

Do not read a page repeatedly. If you cannot complete the proof, reread only that page.

## Exact reference map

PDF page numbers are the page numbers shown in the v1.2 attachment (42 pages total).

### Domain 1: Agentic Architecture & Orchestration — 27%
Read the domain overview on **PDF page 5**.

| Objective | Topic | v1.2 pages | Exact implementation reference | Simple proof |
|---|---|---:|---|---|
| 1.1 | Agent loop and `stop_reason` | 5 | [How tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works) | Trace a request from `tool_use` → tool result → `end_turn`. |
| 1.2 | Coordinator and subagents | 5–6 | [Multiagent orchestration](https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration) | Draw coordinator, search, analysis, and synthesis agents. |
| 1.3 | Subagent invocation and explicit context | 6–7 | [Multiagent orchestration](https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration) | Write one `Task` payload containing complete prior findings. |
| 1.4 | Enforcement and human handoff | 7 | [Extend Claude Code](https://code.claude.com/docs/en/features-overview) | Show what blocks refund before identity verification. |
| 1.5 | Hooks and result normalization | 7–8 | [Extend Claude Code](https://code.claude.com/docs/en/features-overview) | Pseudocode one `PreToolUse` and one `PostToolUse` hook. |
| 1.6 | Sequential versus adaptive decomposition | 8 | Exam Guide only; use Exercise 4 on pages 27–28 | Split a review into local passes and an integration pass. |
| 1.7 | Resume, fork, and stale context | 8–9 | [Start a session](https://platform.claude.com/docs/en/managed-agents/sessions) | Decide resume versus fresh session for three examples. |

### Domain 2: Tool Design & MCP Integration — 18%
Read the domain overview on **PDF page 9**.

| Objective | Topic | v1.2 pages | Exact implementation reference | Simple proof |
|---|---|---:|---|---|
| 2.1 | Tool descriptions and boundaries | 9 | [MCP tools](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) | Rewrite two overlapping tool descriptions. |
| 2.2 | Structured MCP errors | 9–10 | [MCP tool execution errors](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) | Create four error examples, including retry decisions. |
| 2.3 | Scoped tools and `tool_choice` | 10–11 | [Build a tool-using agent](https://platform.claude.com/docs/en/agents-and-tools/tool-use/build-a-tool-using-agent) | Make one agent-tool permission matrix. |
| 2.4 | MCP project/user scope and resources | 11 | [Extend Claude Code](https://code.claude.com/docs/en/features-overview) | Write a safe `.mcp.json` using an environment variable. |
| 2.5 | Read, Write, Edit, Bash, Grep, Glob | 11–12 | [Claude Code tools](https://platform.claude.com/docs/en/managed-agents/tools) | Correctly map ten tasks to these tools. |

### Domain 3: Claude Code Configuration & Workflows — 20%
Read the domain overview on **PDF page 12**.

| Objective | Topic | v1.2 pages | Exact implementation reference | Simple proof |
|---|---|---:|---|---|
| 3.1 | `CLAUDE.md`, imports, rules, permissions | 12–13 | [Claude Code feature overview](https://code.claude.com/docs/en/features-overview) | Make a three-level configuration example. |
| 3.2 | Commands and skills | 13 | [Claude Code feature overview](https://code.claude.com/docs/en/features-overview) | Write one skill with `context: fork`, `allowed-tools`, and `argument-hint`. |
| 3.3 | Path-specific rules | 13–14 | [Claude Code feature overview](https://code.claude.com/docs/en/features-overview) | Create one API rule and one `**/*.test.*` rule. |
| 3.4 | Plan mode versus direct execution | 14–15 | [Claude Code feature overview](https://code.claude.com/docs/en/features-overview) | Label ten tasks and justify plan/direct. |
| 3.5 | Examples, test-first work, interview pattern | 15 | Exam Guide Exercise 2, pages 26–27 | Write an ambiguous prompt with tests and examples. |
| 3.6 | CI, structured output, limits, review isolation | 15–16 | [Claude Code feature overview](https://code.claude.com/docs/en/features-overview) | Write one bounded headless review command. |

### Domain 4: Prompt Engineering & Structured Output — 20%
Read the domain overview on **PDF page 16**.

| Objective | Topic | v1.2 pages | Exact implementation reference | Simple proof |
|---|---|---:|---|---|
| 4.1 | Explicit criteria and false positives | 16–17 | Exam Guide Exercise 4, pages 27–28 | Create report/skip/severity rules with examples. |
| 4.2 | Few-shot prompting | 17 | Exam Guide Task 4.2 and Exercise 3, pages 17, 27 | Write four examples covering ambiguous cases. |
| 4.3 | Tool use and JSON schemas | 17–18 | [How tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works) | Design nullable, optional, enum, and `other` fields. |
| 4.4 | Validation, retry, and feedback | 18–19 | [Build a tool-using agent](https://platform.claude.com/docs/en/agents-and-tools/tool-use/build-a-tool-using-agent) | Trace one failed extraction, correction error, and retry. |
| 4.5 | Message Batches | 19–20 | [Claude Platform docs](https://platform.claude.com/docs/en/docs) | Calculate a batch SLA and selectively resubmit one failure. |
| 4.6 | Independent and multi-pass review | 20 | Exam Guide sample Question 12, pages 34–35 | Compare one-pass and per-file-plus-integration reviews. |

### Domain 5: Context Management & Reliability — 15%
Read the domain overview on **PDF page 20**.

| Objective | Topic | v1.2 pages | Exact implementation reference | Simple proof |
|---|---|---:|---|---|
| 5.1 | Context, case facts, tool-output trimming | 20–21 | Exam Guide only; use support scenario, pages 3–4 | Create a persistent facts block and trim one response. |
| 5.2 | Escalation and ambiguity | 21–22 | Exam Guide sample Questions 1–3, pages 28–30 | Write an escalation tree with three examples. |
| 5.3 | Multi-agent error propagation | 22 | [MCP tool errors](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) | Trace a timeout versus a valid empty result. |
| 5.4 | Large-codebase context and recovery | 22–23 | Exam Guide Task 5.4, pages 22–23 | Create a scratchpad and resume manifest. |
| 5.5 | Human review and confidence calibration | 23–24 | Exam Guide Exercise 3, page 27 | Write a field-level review-routing rule. |
| 5.6 | Provenance, conflict, and uncertainty | 24 | Exam Guide Exercise 4, pages 27–28 | Produce a report with sources, dates, conflicts, and gaps. |

### Reference pages used more than once

| Need | Guide pages |
|---|---:|
| Domain weights and exam blueprint | 3 |
| Six exam scenarios | 3–5 |
| Preparation exercises | 25–28 |
| Twelve explained sample questions | 28–35 |
| Scoring and passing standard | 35 |
| Technology checklist | 39–40 |
| Complete in-scope checklist | 40–41 |
| Complete out-of-scope checklist | 41–42 |
| Version changes from 1.0 to 1.2 | 42 |

## Five references to open first

These cover almost every hands-on topic; use the objective map for individual pages.

1. [How tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works)
2. [Build a tool-using agent](https://platform.claude.com/docs/en/agents-and-tools/tool-use/build-a-tool-using-agent)
3. [Claude Code feature overview](https://code.claude.com/docs/en/features-overview)
4. [MCP tools and errors](https://modelcontextprotocol.io/specification/2025-11-25/server/tools)
5. [Multiagent orchestration](https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration)

## Goal

Pass by learning to choose the best architecture in scenario questions, not by memorizing every bullet. The plan repeatedly combines:

1. **Explain** the concept without notes.
2. **Build** a small working example.
3. **Diagnose** why an alternative solution is weaker.
4. **Retrieve** the decision later with a short quiz.

## Non-negotiable daily routine

### One-hour weekday session

- **10 min:** Closed-book recall of the previous session.
- **35 min:** Read, implement, or solve scenarios.
- **10 min:** Answer 3–5 questions without notes.
- **5 min:** Update the tracker and write one “why this is correct” explanation.

### Two-hour weekend session

- **20 min:** Cumulative recall and error review.
- **50 min:** Reading plus diagramming or implementation.
- **10 min:** Break.
- **45 min:** Hands-on build or timed scenario questions.
- **10 min:** Re-explain the build from memory.
- **5 min:** Update the tracker.

## Rules that prevent passive studying

- Do not reread a section a second time unless an attempted recall or question exposes a gap.
- Make a one-page decision sheet for each domain.
- Keep a lab repository or notebook. A topic is complete only when it produces working output or a documented design.
- Mark every missed question with:
  - the objective number;
  - why the chosen answer was wrong;
  - why the correct answer is architecturally better;
  - when it will be tested again.
- Do not schedule new reading during the final seven days.

## Reading materials

### Required

1. **Exam Guide v1.2**
   - Sections 4–6: blueprint, scenarios, detailed objectives.
   - Section 7: preparation strategy.
   - Section 8: exercises.
   - Section 9: sample questions.
   - Section 17: technologies, in-scope, and out-of-scope topics.
   - Section 18: document-control changes.

### Official documentation to consult

Use the official Anthropic/Claude documentation for implementation details. Search or navigate by product and section name rather than copying third-party answers.

1. **Claude Agent SDK**
   - Agent definitions and system prompts
   - Agent loop and stop reasons
   - Tools and allowed tools
   - Subagents and `Task`
   - Hooks and tool-call interception
   - Session resume and fork

2. **Claude API**
   - Messages and conversation history
   - Tool use and tool results
   - `tool_choice`: auto, any, and forced
   - Structured outputs and JSON Schema
   - Error handling
   - Message Batches API

3. **Claude Code**
   - `CLAUDE.md` hierarchy
   - `@import` and `.claude/rules`
   - Skills and `SKILL.md`
   - `context: fork`, `allowed-tools`, and `argument-hint`
   - Plan mode and Explore
   - MCP configuration
   - `/memory`, `/compact`, and session resume
   - Print/headless mode for CI
   - `--output-format`, `--json-schema`, turn/spend limits
   - System-prompt flags and review instructions

4. **Model Context Protocol**
   - Tool and resource definitions
   - Good tool descriptions
   - Structured tool errors
   - MCP client/server configuration

5. **Supporting implementation references**
   - JSON Schema validation
   - Nullable, optional, required, and enum fields
   - Pydantic or equivalent semantic validation
   - CI examples for pull-request review

### Create your own materials

Maintain these five files:

- `decision-sheets.md`: one page per domain.
- `error-log.md`: every missed question and remediation.
- `architecture-decisions.md`: alternatives, tradeoffs, and when to select each.
- `quiz-bank.md`: questions you write yourself.
- `confidence.csv`: date, domain, score, confidence, note, next action.

## Measurable confidence targets

At the end of each week, self-rate 0–3:

- **0:** Cannot explain the concept.
- **1:** Can recognize it but cannot apply it.
- **2:** Can apply it to a new straightforward scenario.
- **3:** Can apply it, reject weak alternatives, and explain tradeoffs.

Target:

- End of first domain pass: average at least **2/3**.
- End of first integrated pass: average at least **2.5/3**.
- Final week: at least **80%** on each domain, with no repeated critical misunderstanding.

## Daily plan

### Source key for every daily row

- **Guide** means [v1.2 Exam Guide](/Users/sudipsen/Downloads/Claude_Certified_Architect_-_Foundations_Exam_Guide_(v1.2).pdf). `p.9` means displayed PDF page 9.
- **Tool loop docs:** [How tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works)
- **Tool tutorial:** [Build a tool-using agent](https://platform.claude.com/docs/en/agents-and-tools/tool-use/build-a-tool-using-agent)
- **Claude Code docs:** [Extend Claude Code](https://code.claude.com/docs/en/features-overview)
- **MCP docs:** [MCP tools and errors](https://modelcontextprotocol.io/specification/2025-11-25/server/tools)
- **Multiagent docs:** [Multiagent orchestration](https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration)
- **Session docs:** [Start a session](https://platform.claude.com/docs/en/managed-agents/sessions)
- **Built-in tool docs:** [Claude Code/agent tools](https://platform.claude.com/docs/en/managed-agents/tools)

When a row says **read + build**, spend the first 20 minutes reading the exact source and the remaining time producing the required output. Do not search for a different article unless the listed reference does not answer your question.

### Week 0: Baseline and setup — 27 December

| Date | Time | Study | Required output |
|---|---:|---|---|
| Sun 27 Dec | 2 h | **Read:** Guide pp.1–5 and 39–42. Mark unfamiliar terms. Build a five-domain blueprint sheet and take a 20-question diagnostic. | Baseline score by domain, five learning gaps, initialized tracker. |

### Week 1: Agentic architecture and orchestration — 28 December to 3 January

| Date | Time | Study | Required output |
|---|---:|---|---|
| Mon 28 Dec | 1 h | **Read:** Guide p.5 + Tool loop docs, Objective 1.1. | Trace a loop that continues on `tool_use` and stops on `end_turn`. |
| Tue 29 Dec | 1 h | **Read again selectively:** Guide p.5, bottom half of Objective 1.1. Do the anti-pattern tests, not another broad read. | Table of valid and invalid loop-termination signals. |
| Wed 30 Dec | 1 h | **Read:** Guide pp.5–6 + Multiagent docs, Objective 1.2. | Hub-and-spoke architecture for a research pipeline. |
| Thu 31 Dec | 1 h | **Read:** Guide pp.6–9 + Multiagent and Session docs, Objectives 1.3 and 1.7. | Handoff payload with facts, citations, and unresolved questions. |
| Fri 1 Jan | 1 h | **Read:** Guide pp.7–8 + Claude Code docs, Objectives 1.4 and 1.5. | Pseudocode a hook blocking refund before customer verification. |
| Sat 2 Jan | 2 h | **Read:** Guide p.8, Objective 1.6; Guide pp.27–28, Exercise 4. | Trace a local-file plus integration-pass review. |
| Sun 3 Jan | 2 h | **Review:** Guide pp.5–9 and sample questions 1 and 7–9 on pp.28–33. Close the guide before answering from memory. | Domain 1 score at least 70%, corrected error log, confidence rating. |

### Week 2: Tool design and MCP integration — 4–10 January

| Date | Time | Study | Required output |
|---|---:|---|---|
| Mon 4 Jan | 1 h | **Read:** Guide p.9 + MCP docs, Objective 2.1. Focus on tool `description`, input/output, examples, edge cases, and boundaries. | Two ambiguous tools redesigned with explicit boundary descriptions. |
| Tue 5 Jan | 1 h | **Read:** Guide pp.9–10 + MCP docs section “Tool Execution Errors,” Objective 2.2. | Error schema with category, retryability, message, attempted action, and partial result. |
| Wed 6 Jan | 1 h | **Read:** Guide pp.10–11 + Tool tutorial, Objective 2.3. Read the `tool_choice` examples. | Agent-tool permission matrix plus three `tool_choice` examples. |
| Thu 7 Jan | 1 h | **Read:** Guide p.11 + Claude Code docs sections on MCP servers/resources, Objective 2.4. | `.mcp.json` with environment-variable token and one resource catalog. |
| Fri 8 Jan | 1 h | **Read:** Guide pp.11–12 + Built-in tool docs, Objective 2.5. | Ten task-to-tool mappings with one-sentence reasons. |
| Sat 9 Jan | 2 h | **Read:** Guide pp.26–27, Exercise 1 + the Week 2 reference pages above. Then build, not reread. | Test logs showing tool choice, structured errors, retry, and escalation. |
| Sun 10 Jan | 2 h | **Review:** Guide pp.9–12 and sample Question 2 on pp.29–30. Use the docs only to correct misses afterward. | Domain 2 score at least 70%, one-page decision sheet, confidence rating. |

### Week 3: Claude Code configuration and workflows — 11–17 January

| Date | Time | Study | Required output |
|---|---:|---|---|
| Mon 11 Jan | 1 h | **Read:** Guide pp.12–13 + Claude Code docs, Objective 3.1. | Three-level `CLAUDE.md` hierarchy plus `/memory` result. |
| Tue 12 Jan | 1 h | **Read:** Guide p.13 + Claude Code docs sections on skills/frontmatter, Objective 3.2. | Skill with `context: fork`, `allowed-tools`, and `argument-hint`. |
| Wed 13 Jan | 1 h | **Read:** Guide pp.13–14 + Claude Code docs section on path rules, Objective 3.3. | API rule and `**/*.test.*` rule. |
| Thu 14 Jan | 1 h | **Read:** Guide pp.14–15 + Claude Code docs section on plan mode, Objective 3.4. | Ten plan/direct decisions with risk reasons. |
| Fri 15 Jan | 1 h | **Read:** Guide p.15 + Guide Exercise 2 on pp.26–27, Objective 3.5. | Prompt with concrete examples, tests, and interview questions. |
| Sat 16 Jan | 2 h | **Read:** Guide pp.15–16 + Claude Code docs sections on hooks and headless use, Objective 3.6. | Bounded CI review command plus structured findings schema. |
| Sun 17 Jan | 2 h | **Review:** Guide pp.12–16 and sample Questions 4–6 on pp.30–32. Test the configuration before rereading. | Domain 3 score at least 70%, working setup, confidence rating. |

### Week 4: Prompt engineering and structured output — 18–24 January

| Date | Time | Study | Required output |
|---|---:|---|---|
| Mon 18 Jan | 1 h | **Read:** Guide pp.16–17 + Question 12 on pp.34–35, Objective 4.1. | Review rubric with report, skip, and severity examples. |
| Tue 19 Jan | 1 h | **Read:** Guide p.17 + Exercise 3 on p.27, Objective 4.2. | Four few-shot examples covering ambiguity and format. |
| Wed 20 Jan | 1 h | **Read:** Guide pp.17–18 + Tool loop docs, Objective 4.3. | Schema with optional, nullable, enum, and `other` fields. |
| Thu 21 Jan | 1 h | **Read:** Guide pp.18–19 + Tool tutorial, Objective 4.4. | Retry trace with input, failed result, and validation error. |
| Fri 22 Jan | 1 h | **Read:** Guide pp.19–20 + Question 11 on pp.33–34, Objective 4.5. | Blocking/batch decision table and SLA calculation. |
| Sat 23 Jan | 2 h | **Read:** Guide pp.18–20 + Exercise 3 on p.27; build afterward. | Working extraction retry plus multi-pass review trace. |
| Sun 24 Jan | 2 h | **Review:** Guide pp.16–20 and Questions 11–12; then answer 25 self-written questions. | Domain 4 score at least 70%, corrected error log. |

### Week 5: Context management and reliability — 25–31 January

| Date | Time | Study | Required output |
|---|---:|---|---|
| Mon 25 Jan | 1 h | **Read:** Guide pp.20–21, Objective 5.1. | Persistent case-facts block and trimmed 40-field order response. |
| Tue 26 Jan | 1 h | **Read:** Guide pp.21–22 + Question 3 on pp.29–30, Objective 5.2. | Escalation tree for human request, policy gap, and ambiguity. |
| Wed 27 Jan | 1 h | **Read:** Guide p.22 + MCP docs “Tool Execution Errors,” Objective 5.3. | Separate traces for timeout and valid no-match result. |
| Thu 28 Jan | 1 h | **Read:** Guide pp.22–23 + Session docs, Objective 5.4. | Scratchpad and coordinator recovery manifest. |
| Fri 29 Jan | 1 h | **Read:** Guide pp.23–24, Objectives 5.5 and 5.6. | Review-routing rule and claim-source output schema. |
| Sat 30 Jan | 2 h | **Read:** Guide pp.27–28, Exercise 4. Reuse earlier references only when blocked. | Sourced report with conflicts, dates, gaps, and recovery state. |
| Sun 31 Jan | 2 h | **Test:** use Exercises on pp.25–28 and your quiz bank for a 30-question mock. | At least 70%; five fixes and next study actions. |

### Week 6: Integrated customer-support and multi-agent practice — 1–7 February

| Date | Time | Study | Required output |
|---|---:|---|---|
| Mon 1 Feb | 1 h | **Read:** Guide p.3, Scenario 1; p.26, Exercise 1. Use pp.5–11 and 20–22 only for named gaps. | Architecture diagram and eight acceptance tests. |
| Tue 2 Feb | 1 h | **Read:** Guide pp.28–30, Questions 1–3, then implement without the answers visible. | Traces for valid refund, blocked refund, policy gap, and human request. |
| Wed 3 Feb | 1 h | **Read:** Guide pp.9–10 and p.22 + MCP docs. | Logs for timeout, validation, permission, business error, and valid no match. |
| Thu 4 Feb | 1 h | **Read:** Guide p.4, Scenario 3; pp.27–28, Exercise 4 + Multiagent docs. | Coordinator design and two parallel subagent calls. |
| Fri 5 Feb | 1 h | **Read:** Guide pp.6–8 and pp.22–24 + MCP docs for errors. | Report with provenance, conflicts, partial results, and coverage gaps. |
| Sat 6 Feb | 2 h | **Use:** Guide Scenarios 1 and 3 on pp.3–4 as requirements; no new reading. | Two working/simulated flows and an evaluator checklist. |
| Sun 7 Feb | 2 h | **Test:** use Questions 1–9 on pp.28–33 as the model for 30 self-written mixed questions. | At least 75%; every miss labeled concept, reading, or selection error. |

### Week 7: Integrated Claude Code, CI, and extraction practice — 8–14 February

| Date | Time | Study | Required output |
|---|---:|---|---|
| Mon 8 Feb | 1 h | **Read:** Guide pp.12–14 and Exercise 2 on pp.26–27 + Claude Code docs. | Tested configuration precedence, rule, skill, MCP, hook, and `/memory`. |
| Tue 9 Feb | 1 h | **Read:** Guide pp.14–15 + Question 5 on p.30. | Three justified mode decisions and one Explore summary. |
| Wed 10 Feb | 1 h | **Read:** Guide pp.15–16 + Claude Code docs, then Question 10 on p.33. | Bounded CI review command and sample JSON. |
| Thu 11 Feb | 1 h | **Read:** Guide pp.17–19 and Exercise 3 on p.27 + Tool loop docs. | Five edge-case extraction inputs and expected outputs. |
| Fri 12 Feb | 1 h | **Read:** Guide pp.19–20 + Question 11 on pp.33–34. | Batch failure table, custom IDs, and timing calculation. |
| Sat 13 Feb | 2 h | **Read:** Guide pp.16–20 + Question 12 on pp.34–35; then build only. | Structured multi-file and integration-pass review output. |
| Sun 14 Feb | 2 h | **Test:** use Scenarios on pp.3–5, Exercises pp.25–28, and your error log for a 60-question mock. | At least 78% overall and 70%+ in every domain. |

### Week 8: Weakness elimination and timed practice — 15–21 February

| Date | Time | Study | Required output |
|---|---:|---|---|
| Mon 15 Feb | 1 h | **Read:** only the exact Guide pages for your five weakest Mock 2 objectives; then close the guide. | Five one-minute explanations and one tiny example each. |
| Tue 16 Feb | 1 h | **Read:** Guide pp.9–12 and 21–23 + MCP docs. | Fifteen questions on tools, escalation, and context. |
| Wed 17 Feb | 1 h | **Read:** Guide pp.7–8, 12–16, and 20 + Claude Code docs. | Fifteen questions plus an enforcement diagram. |
| Thu 18 Feb | 1 h | **Read:** Guide pp.17–20 + Tool loop docs. | Fifteen questions, one schema, and one retry trace. |
| Fri 19 Feb | 1 h | **Use:** Guide pp.28–35. Cover the explanations and answer every sample question first. | 90%+ with a reason for each rejected alternative. |
| Sat 20 Feb | 2 h | **Test:** use all five scenarios, exercises, and prior misses for a 60-question mock; no notes. | At least 82% overall and 75% per domain. |
| Sun 21 Feb | 2 h | **Correct:** for each repeated miss, read only its objective in Guide pp.5–24 and linked official reference. | Five fresh variants per repeated objective. |

### Final week: Consolidation, not cramming — 22–27 February

| Date | Time | Study | Required output |
|---|---:|---|---|
| Mon 22 Feb | 1 h | **Read:** Guide pp.5–24 only to verify your blank-page recall of all task statements. | Mark every task know/partial/weak. |
| Tue 23 Feb | 1 h | **Read:** scenario descriptions on pp.3–5; close the guide and write one drill for each scenario type. | At least 80% with one-sentence rationale per answer. |
| Wed 24 Feb | 1 h | **Review:** your five decision sheets; verify only uncertain items against pp.5–24. | Ten phrase-to-strategy mappings. |
| Thu 25 Feb | 1 h | **Test:** 25 mixed questions from your error log and Guide sample-question patterns; no new reading. | At least 85%; no repeat miss. |
| Fri 26 Feb | 1 h | **Read:** Guide pp.2–3 and pp.35–38 plus your five one-page sheets. | ID, exam logistics, workstation, food, and sleep plan confirmed. |
| Sat 27 Feb | — | **Read:** one-page sheets only for at most 30 minutes. No guide or new questions after that. | Calm execution using the answer method below. |

## Hands-on lab portfolio

Complete these by the indicated dates. They are the replacement for memorization.

| Lab | Completion | Proof of completion |
|---|---|---|
| Agentic loop | 29 Dec | Trace showing `tool_use` followed by tool result and `end_turn`. |
| Refund enforcement hook | 1 Jan | Test proves a blocked operation cannot proceed. |
| Multi-file review decomposition | 2 Jan | Per-file findings plus separate integration findings. |
| Ambiguous MCP tool set | 4–10 Jan | Correct routing across ten ambiguous prompts. |
| Structured MCP errors | 5 Jan | Recovery behavior for four error categories. |
| Claude Code configuration project | 11–17 Jan | Rules, skill, MCP, permissions, hooks, and CI command all work. |
| Extraction/retry pipeline | 20–23 Jan | Valid schema, semantic checks, and corrective retry. |
| Context and provenance demo | 25–30 Jan | Facts survive compaction; claims retain sources and dates. |
| Support-agent capstone | 1–6 Feb | Verification, refund policy, errors, and human handoff. |
| Research-agent capstone | 4–7 Feb | Dynamic delegation, parallel work, conflicts, and coverage gaps. |
| CI code-review capstone | 8–13 Feb | Structured, bounded, independent, multi-pass review. |
| Batch-processing design | 12 Feb | SLA and selective failure recovery explained without notes. |

## Question-answer method for the real exam

Use this process for every scenario:

1. Circle the **actual requirement**: reliability, latency, correctness, attribution, compliance, or cost.
2. Identify the relevant layer:
   - model behavior;
   - tool interface;
   - deterministic hook/permission;
   - orchestration;
   - context;
   - validation;
   - human review.
3. Prefer the smallest root-cause fix before adding infrastructure.
4. Prefer **deterministic enforcement** over prompting when compliance must be guaranteed.
5. Reject options that are broad, speculative, sentiment-based, self-confidence-based, or unrelated to the stated failure.
6. For CI and batch questions, distinguish blocking workflows from latency-tolerant workflows.
7. For extraction questions, separate syntax/schema failure from semantic failure and missing source information.
8. For multi-agent questions, verify explicit context passing, scoped tools, structured errors, and provenance.
9. If unsure, identify which objective the scenario tests and choose the option directly addressing that objective.
10. Flag, move on, and return; avoid spending more than the average time of about **two minutes per item**.

## Weekly review scorecard

Fill this at the end of each Sunday.

| Week | D1 /3 | D2 /3 | D3 /3 | D4 /3 | D5 /3 | Quiz % | Hours | One next action |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Baseline |
| 1 |
| 2 |
| 3 |
| 4 |
| 5 |
| 6 |
| 7 |
| 8 |
| Final |

## Recovery rule when a day is missed

Do not double the next day. Use:

1. Do the next scheduled hands-on task.
2. Move the missed reading to the next Sunday review block.
3. If a mock exam is missed, do it the next day only by replacing reading—not by sacrificing sleep.
4. Keep two low-value reread sessions available to cancel in favor of missed labs.

## Stop conditions

The plan is succeeding when:

- you can explain each domain from a blank page;
- you can build or diagram every major pattern;
- your questions include rejected alternatives and tradeoffs;
- your mock score is trending upward;
- repeated mistakes are eliminated rather than merely recognized.

If a domain remains below 70% by 21 February, replace final mixed review with 20–30 minutes of targeted questions for that domain plus a small rebuild exercise. Do not attempt to reread the entire guide.
