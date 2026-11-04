# ADR-001 - Quality rubric design
## Status
Accepted
## Context
The pipeline needs a quality threshold that cannot hide structural failures behind an average.
## Decision
Use four 1-4 dimensions with average >= 3.0 plus mandatory deterministic gates.
## Alternatives considered
- Pass on average only. Rejected because a strong prose score could mask a policy/schema failure.
- Binary rubric only. Rejected because it loses useful quality gradation.
## Evidence
Module 3 evaluation separated deterministic gates from rubric scoring.
## Consequences
Clearer pass logic; slightly more evaluation configuration.
## Open risks
Rubric dimensions may need recalibration for new workflow types.
