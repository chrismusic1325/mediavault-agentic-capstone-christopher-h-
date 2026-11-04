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
