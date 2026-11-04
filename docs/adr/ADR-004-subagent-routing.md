# ADR-004 - Subagent scoping and routing
## Status
Accepted
## Context
Planning, implementation, review, and testing need different permissions and independence.
## Decision
Use scoped roles and deterministic path routing where rules are stable.
## Alternatives considered
- One general agent. Rejected because it collapses independence and least privilege.
- Agentic routing for every path. Rejected for simple explicit path rules.
## Evidence
Reviewer boundary test and Module 3 planner/reviewer separation surfaced issues that a single role could have silently repaired.
## Consequences
More role definitions, clearer accountability.
## Open risks
Complex mixed tasks may still require orchestrator judgment.
