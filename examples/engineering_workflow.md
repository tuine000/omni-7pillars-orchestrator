# Software Engineering Workflow Example

Demonstrates how the Omni 7-Pillar Framework handles a complex software refactoring task.

## Task Objective
Migrate an authentication module from session cookies to JWT tokens while maintaining zero downtime.

---

## Execution Flow

```text
[Pillar 1: Knowledge Graph]
-> understand-chat --query "Find all middleware functions importing session authentication"

[Pillar 2: Persistent Memory]
-> learn --query "auth security guidelines and token expiration policy"

[Pillar 3: Context Savings]
-> context-save --label "pre-auth-migration"

[Pillar 4: Safety Check]
-> varlock audit

[Pillar 5: Parallel Execution]
-> subagent-orchestrator --task "refactor JWT generator" --task "update API middleware"

[Pillar 6: Logic Audit]
-> vibe-code-auditor --target src/auth/
```
