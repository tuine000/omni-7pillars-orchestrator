# 🌌 Omni 7-Pillar AI Orchestration Framework (`omni-7pillars-orchestrator`)

[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg?style=for-the-badge)](https://github.com/)
[![License](https://img.shields.io/badge/license-MIT-green.svg?style=for-the-badge)](LICENSE)
[![Platforms](https://img.shields.io/badge/supported-Claude%20%7C%20Gemini%20%7C%20Cursor%20%7C%20Codex%20%7C%20Antigravity-orange.svg?style=for-the-badge)](#-installation--setup)
[![Architecture](https://img.shields.io/badge/architecture-7--Pillar--Core-purple.svg?style=for-the-badge)](#-the-7-pillars-architecture-deep-dive)

> **Omni 7-Pillar AI Orchestration Framework** is a production-grade, multi-domain cognitive framework designed for modern AI Coding Assistants and Autonomous Agents (Claude Code, Gemini CLI, Cursor IDE, OpenAI Codex, and Antigravity). It standardizes reasoning, persistent memory, context compression, fact verification, safety guardrails, and parallel subagent execution into a single unified skill.

---

## 📌 Table of Contents
- [✨ Why Omni 7-Pillar?](#-why-omni-7-pillar)
- [🏛️ The 7 Pillars Architecture Deep-Dive](#️-the-7-pillars-architecture-deep-dive)
- [📦 Framework Directory Structure](#-framework-directory-structure)
- [🚀 Installation & Setup](#-installation--setup)
  - [Automatic Cross-Platform Installer](#automatic-cross-platform-installer)
  - [Manual Installation](#manual-installation)
- [💡 Usage & Invocation Patterns](#-usage--invocation-patterns)
- [🔍 Domain-Specific Use Cases](#-domain-specific-use-cases)
- [🛡️ Safety & Guardrails](#️-safety--guardrails)
- [📊 Benchmark & Quality Audit](#-benchmark--quality-audit)
- [🤝 Contributing & License](#-contributing--license)

---

## ✨ Why Omni 7-Pillar?

Modern AI agents often suffer from **context drift**, **token inflation**, **hallucination of logic premises**, and **accidental execution of destructive commands**. 

The **Omni 7-Pillar Framework** addresses these vulnerabilities by establishing a rigorous execution protocol before, during, and after agent task resolution.

### Key Benefits
- 🧠 **Zero Context Loss**: Integrates persistent memory and knowledge graphs so the agent never forgets architectural decisions.
- ⚡ **Up to 60% Token Economy**: Prunes redundant log dumps, stack traces, and stashes working state to disk.
- 🔒 **Enterprise-Grade Safety**: Intercepts destructive commands (`rm -rf`, `git reset --hard`) and audits secret leaks before execution.
- 🚀 **Parallel Acceleration**: Orchestrates multi-file refactoring across parallel quota-aware subagents.
- ✍️ **Natural Humanized Output**: Automatically strips robotic AI clichés (`delve`, `testament`, `tapestry`, `vital role`) for clear communication.

---

## 🏛️ The 7 Pillars Architecture Deep-Dive

```mermaid
graph TD
    A[User Request] --> B[Omni 7-Pillar Orchestrator Engine]
    
    subgraph Core Pillars
        B --> C[1. Knowledge Graph Retrieval]
        B --> D[2. Persistent Memory & Learning]
        B --> E[3. Prompt Optimization & Humanizing]
        B --> F[4. Context Economy & Pruning]
        B --> G[5. Fact Verification & Logic Check]
        B --> H[6. Safety & Privacy Guardrails]
        B --> I[7. Parallel Subagent Orchestration]
    end
    
    C --> J[Graphify / Understand-Chat / LLM-Wiki]
    D --> K[Claude-Mem / Learn / Codebase-Memory]
    E --> L[Enhance-Prompt / Humanizer / Unslop]
    F --> M[Context-Save / Token-Pruning / Caching]
    G --> N[Fact-Checker / Logic-Lens / Code-Auditor]
    H --> O[Careful / Guard / Varlock Security]
    I --> P[Subagent-Orchestrator / Parallel-CLI]
    
    J & K & L & M & N & O & P --> Q[Verified & Optimized Execution]
```

### Detailed Pillar Capabilities

| # | Pillar Name | Operational Focus | Integrated Tools & Skills |
|---|---|---|---|
| 1 | **Knowledge Graph Retrieval** | Maps AST dependencies, code symbol graphs, and project documentation structure. | `graphify`, `understand-chat`, `hermes-llm-wiki`, `llm-wiki`, `notion` |
| 2 | **Persistent Memory & Learning** | Retains cross-session learnings, entity states, user preferences, and bug gotchas. | `claude-mem`, `agent-memory-systems`, `codebase-memory-mcp`, `learn`, `continuous-learning` |
| 3 | **Prompt Optimization & Humanizing** | Rewrites underspecified prompts and formats output for immediate ADHD-friendly clarity. | `enhance-prompt`, `prompt-optimizer`, `humanizer`, `unslop`, `i-have-adhd` |
| 4 | **Context Economy & Pruning** | Manages working memory on disk (`.gstack`), prunes dead log outputs, and applies KV caching. | `recursive-context-pruning-token-budgeting`, `context-save`, `context-restore`, `llm-cost-optimizer` |
| 5 | **Fact Verification & Logic Audit** | Audits code assumptions, verifies API contracts, and validates fact claims. | `fact-checker`, `logical-lens`, `objection-preemptor`, `qa-only`, `vibe-code-auditor` |
| 6 | **Safety & Privacy Guardrails** | Intercepts high-risk shell commands, enforces file write boundaries, and protects secrets. | `careful`, `guard`, `varlock`, `skill-security-auditor` |
| 7 | **Parallel Subagent Orchestration** | Decomposes heavy workloads into isolated subagents running parallel execution threads. | `subagent-orchestrator`, `hermes-subagent-driven-development`, `parallel-cli` |

---

## 📦 Framework Directory Structure

```text
omni-7pillars-orchestrator/
├── SKILL.md                          # Main Skill instruction file & YAML frontmatter
├── README.md                         # Detailed GitHub open-source documentation
├── LICENSE                           # MIT Open Source License
├── scripts/
│   └── install.py                    # Cross-platform multi-agent installer script
├── references/
│   └── pillar_mapping.md             # In-depth technical mapping of all 7 pillars
└── examples/
    ├── engineering_workflow.md        # Real-world Software Engineering execution example
    └── business_research.md           # Real-world Business & Market Research example
```

---

## 🚀 Installation & Setup

### Automatic Cross-Platform Installer

Clone the repository and run `scripts/install.py` using Python 3:

```bash
git clone https://github.com/your-username/omni-7pillars-orchestrator.git
cd omni-7pillars-orchestrator
python scripts/install.py --target all
```

#### Supported Targets:
- **All Compatible Platforms:** `python scripts/install.py --target all`
- **Claude Code CLI:** `python scripts/install.py --target claude`
- **Gemini CLI:** `python scripts/install.py --target gemini`
- **Cursor IDE:** `python scripts/install.py --target cursor`
- **OpenAI Codex:** `python scripts/install.py --target codex`
- **Antigravity Global:** `python scripts/install.py --target global_antigravity`
- **Current Workspace:** `python scripts/install.py --target workspace`

---

### Manual Installation

To install manually, copy the entire `omni-7pillars-orchestrator` folder into your AI assistant's skill root:

- **Workspace Local**: `.agents/skills/omni-7pillars-orchestrator/`
- **Antigravity Global**: `~/.agents/skills/omni-7pillars-orchestrator/`
- **Claude Code**: `~/.claude/skills/omni-7pillars-orchestrator/`
- **Gemini CLI**: `~/.gemini/skills/omni-7pillars-orchestrator/`

---

## 💡 Usage & Invocation Patterns

The framework automatically activates for complex requests. You can also explicitly trigger it:

### Explicit Prompt Trigger
```text
Use omni-7pillars-orchestrator to audit and refactor the authentication pipeline.
```

### Multi-Domain Prompt Examples
- **Engineering**: *"Refactor database layer from PostgreSQL to Neon using 7-Pillar orchestration."*
- **Research**: *"Conduct market research on vector databases, verify all benchmark metrics, and humanize the final report."*
- **Writing**: *"Write an architectural pitch deck summary, prune unnecessary jargon, and format for ADHD readers."*

---

## 🛡️ Safety & Guardrails

The framework strictly enforces non-destructive safeguards:
- ❌ **Interception**: Command execution of dangerous flags (`-rf`, `--force`, `DROP DATABASE`) requires interactive confirmation.
- 🔒 **Secrets Protection**: Environment files containing tokens or keys are audited via `varlock` before file modifications.

---

## 📄 License

Distributed under the **MIT License**. See [`LICENSE`](LICENSE) for details.
