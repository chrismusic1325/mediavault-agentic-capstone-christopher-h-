# Governance Policy

## Default
All permissions are denied unless explicitly granted.

## Classification levels
public < internal < confidential

## Role rules
- Orchestrator: full workflow coordination; confidential retrieval; destructive operations require human checkpoint.
- Planner: read-only; internal retrieval; no shell or writes.
- Implementer: scoped writes; no delete; internal retrieval.
- Reviewer: read/list only; internal retrieval; no update/delete/write.
- Tester: run tests; no source modification.
- Documentation Writer: internal documentation; no persistent-state mutation.

## Escalation
Stop and request human review when:
- repository and memory conflict changes implementation scope;
- a required deterministic gate fails;
- a reviewer returns REVISE;
- an action is destructive or externally visible;
- a role requests data above its classification ceiling.

## Rollback
Any deterministic conversion or policy change must be isolated in a revertible commit. Revert when regression checks fail or a previously passing holdout case becomes failing.

## Secrets
Credentials are environment-provided only and must never be committed.
