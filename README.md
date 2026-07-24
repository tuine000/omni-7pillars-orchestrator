# 🌌 Omni 7-Pillar AI Orchestration Framework (`omni-7pillars-orchestrator`)

[![Version](https://img.shields.io/badge/version-1.2.0-blue.svg?style=for-the-badge)](https://github.com/tuine000/omni-7pillars-orchestrator)
[![License](https://img.shields.io/badge/license-MIT-green.svg?style=for-the-badge)](LICENSE)
[![Platforms](https://img.shields.io/badge/supported-Claude%20%7C%20Gemini%20%7C%20Cursor%20%7C%20Codex%20%7C%20Antigravity-orange.svg?style=for-the-badge)](#-multi-agent-installation)
[![Architecture](https://img.shields.io/badge/architecture-7--Pillar--Core-purple.svg?style=for-the-badge)](#-the-7-pillars-architecture-deep-dive)

> **Omni 7-Pillar AI Orchestration Framework** is an enterprise-grade, multi-domain cognitive orchestration engine designed for modern AI Coding Assistants and Autonomous Agents (Claude Code, Gemini CLI, Cursor IDE, OpenAI Codex, and Antigravity). 

It standardizes reasoning, persistent memory, AST dependency mapping, tool-specific prompt routing (`prompt-master`), context token budgeting, fact verification, non-destructive safety guardrails, and parallel subagent execution into a single unified skill package.

---

## 📌 Executive Overview & Core Problem Addressed

Traditional AI coding assistants often suffer from 4 critical operational failures during long-running software engineering tasks:
1. 🧠 **Context Drift & Memory Loss**: AI forgets architectural decisions made 10 turns ago.
2. 💸 **Token Inflation & Cost Escalation**: Dumping massive raw stack traces and log files drains LLM context budgets rapidly.
3. ⚠️ **Hallucinated Contracts & Logic Flaws**: Generating code against non-existent API signatures or broken assumptions.
4. 💣 **Destructive Command Execution**: Accidental execution of dangerous shell operations (`rm -rf`, `git reset --hard`).

The **Omni 7-Pillar Framework** solves these vulnerabilities by establishing a strict 7-phase operational protocol enforced automatically before, during, and after agent task execution.

---

## 🏛️ The 7 Pillars Architecture Deep-Dive

```mermaid
graph TD
    A[User Goal / Task Request] --> B[Omni 7-Pillar Orchestration Engine]
    
    subgraph Cognitive Layer
        B --> C[1. Knowledge Graph Retrieval]
        B --> D[2. Persistent Memory & Learning]
        B --> E[3. Tool-Specific Prompting & Humanizing]
    end
    
    subgraph Efficiency & Safety Layer
        B --> F[4. Context Economy & Token Pruning]
        B --> G[5. Fact Verification & Logic Audit]
        B --> H[6. Non-Destructive Safety Guardrails]
    end
    
    subgraph Execution Layer
        B --> I[7. Parallel Subagent Orchestration]
    end
    
    C --> J[Graphify / Understand-Chat / LLM-Wiki]
    D --> K[Claude-Mem / Learn / Codebase-Memory]
    E --> L[Prompt-Master / EARS Syntax / Humanizer]
    F --> M[Context-Save / Token-Pruning / KV Caching]
    G --> N[Fact-Checker / Logic-Lens / Vibe-Auditor]
    H --> O[Careful / Guard / Varlock Credentials]
    I --> P[Subagent-Orchestrator / Parallel-CLI]
    
    J & K & L & M & N & O & P --> Q[Production-Ready Verified Code Delivery]
```

### Technical Capability Matrix

| # | Pillar Name | Engineering Focus | Integrated Tools & Skills |
|---|---|---|---|
| 1 | **Knowledge Graph Retrieval** | Parses AST code symbols, dependency graphs, and architecture relationships before file modifications. | `graphify`, `understand-chat`, `hermes-llm-wiki`, `notion` |
| 2 | **Persistent Memory & Learning** | Retains cross-session state, project gotchas, entity decisions, and developer preferences. | `claude-mem`, `agent-memory-systems`, `codebase-memory-mcp`, `learn` |
| 3 | **Tool-Specific Prompting & Humanizing** | Rewrites requirements via EARS syntax (`prompt-optimizer`), applies tool routing (`prompt-master`), and strips AI clichés (`humanizer`, `unslop`). | `enhance-prompt`, `prompt-optimizer`, `prompt-master`, `humanizer`, `unslop`, `i-have-adhd` |
| 4 | **Context Economy & Token Savings** | Stashes active working state to disk (`.gstack`), prunes dead log dumps, and optimizes KV caching (up to 60% token savings). | `recursive-context-pruning-token-budgeting`, `context-save`, `context-restore`, `llm-cost-optimizer` |
| 5 | **Fact Verification & Logic Audit** | Audits code assumptions, verifies API contracts, and executes static vulnerability scans. | `fact-checker`, `logical-lens`, `objection-preemptor`, `vibe-code-auditor` |
| 6 | **Safety & Privacy Guardrails** | Intercepts high-risk shell commands (`rm -rf`, `git reset`) and audits `.env` secret leaks. | `careful`, `guard`, `varlock`, `skill-security-auditor` |
| 7 | **Parallel Subagent Orchestration** | Decomposes heavy multi-file workloads across parallel, quota-aware worker subagents. | `subagent-orchestrator`, `hermes-subagent-driven-development`, `parallel-cli` |

---

## 🎯 Tool-Specific Prompt Routing Engine (`prompt-master`)

Pillar 3 incorporates `prompt-master` to dynamically tailor prompt structures based on the target LLM engine:

- **Claude (Opus 4.8 / 4.7 / Sonnet)**: Front-loads intent, uses structured XML tags (`<context>`, `<task>`, `<constraints>`), and explicitly limits over-engineering.
- **ChatGPT / GPT-5.x**: Generates compact, high-density prompts with strict output boundary enforcement.
- **Cursor IDE / Coding Agents**: Enforces explicit file scope, acceptance criteria, and non-destructive refactoring rules.
- **Midjourney & Generative Image AI**: Formats artistic parameter prompts (Lighting, Lens, Style, Aspect Ratio `--ar`).

---

## 🚀 Multi-Agent Installation & Quick Start

### Automatic Multi-Target Installer (Python 3)

```bash
git clone https://github.com/tuine000/omni-7pillars-orchestrator.git
cd omni-7pillars-orchestrator
python scripts/install.py --target all
```

#### Selective Target Deployment:
- **All Agents:** `python scripts/install.py --target all`
- **Claude Code CLI:** `python scripts/install.py --target claude`
- **Gemini CLI:** `python scripts/install.py --target gemini`
- **Cursor IDE:** `python scripts/install.py --target cursor`
- **OpenAI Codex:** `python scripts/install.py --target codex`
- **Antigravity Global:** `python scripts/install.py --target global_antigravity`

---

## 🛠️ Real-World Engineering Workflows

### Example: Refactoring Legacy Authentication
```text
[Phase 1: Knowledge Graph]
-> understand-chat --query "Find all functions calling legacy session auth"

[Phase 2: Persistent Memory]
-> learn --query "JWT security guidelines and token expiration policies"

[Phase 3: Tool-Specific Prompting]
-> prompt-master --tool "claude" --task "refactor auth middleware to JWT"

[Phase 4: Safety & Secret Guardrail]
-> varlock audit .env

[Phase 5: Parallel Subagent Execution]
-> subagent-orchestrator --task "refactor JWT handler" --task "write unit tests"

[Phase 6: Static Code & Logic Audit]
-> vibe-code-auditor --target src/auth/
```

---

## 📄 License

Distributed under the **MIT License**. See [`LICENSE`](LICENSE) for details.
