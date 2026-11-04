# ADR-002 - Memory layout
## Status
Accepted
## Context
Session context, durable decisions, and agent instructions serve different lifetimes.
## Decision
Keep durable decisions/reflections under `.memory`, role behavior in agent/skill files, and transient task context outside persistent memory.
## Alternatives considered
- Put everything in the prompt. Rejected because history becomes unbounded and hard to audit.
- Trust memory over repository state. Rejected after the pagination mismatch incident.
## Evidence
Planner/reviewer run found memory claimed DAO pagination existed while current code did not.
## Consequences
Better scope control and stale-memory handling.
## Open risks
Memory still needs periodic pruning/superseding.
