# Routing and Tool Grant Map

| Role | Purpose | Storage | Retrieval | Write source | Tests | Human checkpoint |
|---|---|---|---|---|---|---|
| Orchestrator | coordinate | read/write/update/delete/audit | confidential | no direct feature edit | may invoke | destructive/external |
| Planner | plan | read/list | internal | no | no | unresolved design |
| Implementer | implement | read/list/write/update | internal | yes | limited | scope expansion |
| Reviewer | independent review | read/list only | internal | no | no | REVISE/conflict |
| Tester | verify | read/list | internal | no | yes | failing acceptance |
| Documentation Writer | document | read/list only | internal | docs output only | no | confidential/state change |

Global tool access is intentionally avoided.

## Why each boundary exists
Planner reads and retrieves only: prevents planning from changing its own evidence. Implementer writes only the approved feature and lesson: prevents unapproved changes. Reviewer retrieves and reads only: prevents self-approval through editing. Tester runs checks without editing production: prevents fixing tests to hide defects. Orchestrator coordinates, does not substitute for independent roles. Documentation-writer cannot change application source. MCP roles are fixed when the server starts, not selectable as tool arguments. See scripts/mcp_stdio.py for exact input/output schemas and error handling.
