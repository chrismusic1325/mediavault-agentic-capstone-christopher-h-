# ADR-006 - Convert handoff validation to deterministic code
## Status
Accepted
## Context
Schema validation became stable, repeatable, fully specifiable, and runs frequently.
## Decision
Replace agentic handoff validation with deterministic required-field checks.
## Alternatives considered
- Keep the agent. Rejected: recorded 45 s and $0.003/run with no language-understanding value.
- Smaller model/tighter prompt. Rejected: preserves inference latency, variance, and governance overhead.
## Evidence
Before: 45.0 s and $0.003/run. After: 0.2 s, $0, identical output, same seven deterministic checks passing.
## Consequences
99.6% latency reduction and zero token cost for the step; less flexible error prose.
## Open risks
Schema evolution must update tests and validation rules together.
