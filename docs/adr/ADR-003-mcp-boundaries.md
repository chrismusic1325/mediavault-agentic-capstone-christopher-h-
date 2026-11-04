# ADR-003 - MCP storage and retrieval boundaries
## Status
Accepted
## Context
Persistent state changes and retrieval access have different risk profiles.
## Decision
Use separate storage/retrieval services with per-role allow-lists and classification ceilings.
## Alternatives considered
- Global tool access. Rejected because it expands blast radius.
- Prompt-only restrictions. Rejected because instructions are not enforcement.
## Evidence
Policy-bypass test denies reviewer `update_entry`; retrieval tests withhold confidential content from internal roles.
## Consequences
More configuration, stronger auditability.
## Open risks
Allow-list drift must be tested in CI.
