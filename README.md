# 🌌 Omni 7-Pillar AI Orchestration Framework (`omni-7pillars-orchestrator`)

[![Version](https://img.shields.io/badge/version-1.1.0-blue.svg?style=for-the-badge)](https://github.com/)
[![License](https://img.shields.io/badge/license-MIT-green.svg?style=for-the-badge)](LICENSE)
[![Platforms](https://img.shields.io/badge/supported-Claude%20%7C%20Gemini%20%7C%20Cursor%20%7C%20Codex%20%7C%20Antigravity-orange.svg?style=for-the-badge)](#-installation--setup)
[![Architecture](https://img.shields.io/badge/architecture-7--Pillar--Core-purple.svg?style=for-the-badge)](#-the-7-pillars-architecture-deep-dive)

> **Omni 7-Pillar AI Orchestration Framework** is a production-grade, multi-domain cognitive framework designed for modern AI Coding Assistants and Autonomous Agents (Claude Code, Gemini CLI, Cursor IDE, OpenAI Codex, and Antigravity). It standardizes reasoning, persistent memory, context compression, fact verification, safety guardrails, and parallel subagent execution into a single unified skill.

---

## 🏛️ The 7 Pillars Architecture Deep-Dive

| # | Pillar Name | Operational Focus | Integrated Tools & Skills |
|---|---|---|---|
| 1 | **Knowledge Graph Retrieval** | Maps AST dependencies, code symbol graphs, and project documentation structure. | `graphify`, `understand-chat`, `hermes-llm-wiki`, `llm-wiki`, `notion` |
| 2 | **Persistent Memory & Learning** | Retains cross-session learnings, entity states, user preferences, and bug gotchas. | `claude-mem`, `agent-memory-systems`, `codebase-memory-mcp`, `learn`, `continuous-learning` |
| 3 | **Prompt Optimization & Humanizing** | Rewrites requirements, formats for ADHD readability, and routes tool-specific prompts. | `enhance-prompt`, `prompt-optimizer`, `prompt-master`, `humanizer`, `unslop`, `i-have-adhd` |
| 4 | **Context Economy & Pruning** | Manages working memory on disk (`.gstack`), prunes dead log outputs, and applies KV caching. | `recursive-context-pruning-token-budgeting`, `context-save`, `context-restore`, `llm-cost-optimizer` |
| 5 | **Fact Verification & Logic Audit** | Audits code assumptions, verifies API contracts, and validates fact claims. | `fact-checker`, `logical-lens`, `objection-preemptor`, `qa-only`, `vibe-code-auditor` |
| 6 | **Safety & Privacy Guardrails** | Intercepts high-risk shell commands, enforces file write boundaries, and protects secrets. | `careful`, `guard`, `varlock`, `skill-security-auditor` |
| 7 | **Parallel Subagent Orchestration** | Decomposes heavy workloads into isolated subagents running parallel execution threads. | `subagent-orchestrator`, `hermes-subagent-driven-development`, `parallel-cli` |

---

## 🚀 Installation & Setup

```bash
git clone https://github.com/tuine000/omni-7pillars-orchestrator.git
cd omni-7pillars-orchestrator
python scripts/install.py --target all
```

---

## 📄 License

Distributed under the **MIT License**. See [`LICENSE`](LICENSE) for details.
