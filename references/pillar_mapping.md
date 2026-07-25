# Omni 7-Pillar Tool & Sub-Skill Mapping Reference

Comprehensive technical breakdown of all 7 pillars and their corresponding tools and capabilities.

---

## 🏛️ Pillar 1: Knowledge Graph Retrieval
- **Objective**: Structural codebase and domain knowledge mapping before executing file edits.
- **Key Tools**:
  - `graphify`: Dependency graph parsing for codebase symbols.
  - `understand-chat` / `understand-explain`: Multi-layer AST navigation.
  - `llm-wiki` / `hermes-llm-wiki`: Markdown knowledge base query engine.
  - `notion`: Workspace documentation lookup.

---

## 🧠 Pillar 2: Persistent Memory & Learning
- **Objective**: Cross-session state retention, entity tracking, and lesson logging.
- **Key Tools**:
  - `claude-mem`: Continuous conversation & memory ingestion.
  - `agent-memory-systems`: Unified memory indexing.
  - `codebase-memory-mcp`: Codebase state tracking across pull requests.
  - `learn`: Automated logging of bugs, gotchas, and user preferences.

---

## ✏️ Pillar 3: Prompt Optimization & Humanizing
- **Objective**: Intent refinement, tool-specific prompt routing, AI slop removal, and ADHD-optimized formatting.
- **Key Tools**:
  - `enhance-prompt`: Objective refinement.
  - `prompt-optimizer`: EARS requirement syntax specification generator.
  - `prompt-master`: Tool-specific prompt engineering (Claude Opus XML tags, GPT compact prompts, Cursor coding agent specs, Midjourney AI art prompts).
  - `no-ai-slop` / `humanizer` / `unslop`: Stripping artificial AI buzzwords ("delve", "testament", "tapestry", "beacon", "synergy") and corporate preambles.
  - `i-have-adhd`: Output formatting for fast scanning (direct answers, numbered steps, <= 5 item lists).

---

## 📉 Pillar 4: Context Economy & Pruning
- **Objective**: Token budgeting, disk stashing (`.gstack`), and KV cache optimization.
- **Key Tools**:
  - `recursive-context-pruning-token-budgeting`: Stack trace and log dump pruning.
  - `context-save` / `context-restore`: Stash working state to disk.
  - `prompt-caching`: KV cache optimization for system prompts.

---

## 🔍 Pillar 5: Fact Verification & Logic Audit
- **Objective**: Logic premise testing, contract verification, and vulnerability scanning.
- **Key Tools**:
  - `fact-checker`: Empirical verification of data claims and API signatures.
  - `logical-lens` / `objection-preemptor`: Counter-argument audit.
  - `vibe-code-auditor` / `qa-only`: Static code audit and regression testing.

---

## 🛡️ Pillar 6: Safety & Privacy Guardrails
- **Objective**: Command safety interception and environment secret auditing.
- **Key Tools**:
  - `careful` / `guard`: Command interception (`rm -rf`, `git reset --hard`).
  - `varlock`: `.env` credential audit and secret obfuscation.
  - `skill-security-auditor`: Pre-execution security check for external skills.

---

## ⚡ Pillar 7: Parallel Subagent Orchestration
- **Objective**: Parallel task decomposition across isolated subagents.
- **Key Tools**:
  - `subagent-orchestrator`: Coordinating worker subagents with shared task pools.
  - `hermes-subagent-driven-development`: Two-stage PR review and subagent plan execution.
  - `parallel-cli`: Multi-threaded background CLI orchestration.
