# Architecture Narrative

## Coordination model
A parent Orchestrator delegates to specialized roles rather than giving one agent every tool.

```text
Human request
    |
    v
Orchestrator
    |
    +--> Planner (read-only, internal retrieval)
    |
    +--> Implementer (approved writes only)
    |
    +--> Reviewer (read-only independent review)
    |
    +--> Tester (tests/evals)
    |
    +--> Documentation Writer (internal docs only)
    |
    v
Human merge / escalation checkpoint
```

## Why this model
Planning and review benefit from contextual judgment, while schema validation, path routing, policy allow-lists, and CI integrity are deterministic. Human accountability remains at unresolved design decisions, destructive actions, and merge approval.

## Data flow
1. Orchestrator receives task.
2. Retrieval returns classification-filtered lessons with citations.
3. Planner compares memory against current repository facts.
4. Implementer receives an approved structured handoff.
5. Deterministic validator checks the handoff schema.
6. Reviewer independently inspects the proposed result.
7. Tester runs deterministic/evaluation checks.
8. Audit artifacts preserve decisions, failures, retries, and escalation.

## MCP boundaries
Storage and retrieval are separate narrow services. Storage operations are allow-listed per role. Retrieval applies classification ceilings and returns source identifiers.

## Security
- deny by default
- role-scoped operations
- read-only reviewer
- internal/confidential classification ceilings
- no secrets in repository
- CI policy and evaluation gates
