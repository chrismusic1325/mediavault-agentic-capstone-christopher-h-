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

