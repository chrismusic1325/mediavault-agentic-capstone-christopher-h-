# ADR-005 - Governance policy
## Status
Accepted
## Context
Documented policy alone does not prevent tool overreach.
## Decision
Deny by default, enforce role permissions in allow-lists/tests, and require human escalation for destructive or ambiguous actions.
## Alternatives considered
- Trust agent instructions. Rejected because prompt compliance is not a security boundary.
- Give all roles same tools. Rejected because Reviewer independence would be lost.
## Evidence
Policy suite reached 5/5; capstone test proves reviewer storage update is denied.
## Consequences
More configuration and tests; safer evolution.
## Open risks
Repository branch-protection settings require periodic audit.
