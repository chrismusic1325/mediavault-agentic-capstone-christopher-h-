# MediaVault Agentic Capstone

A fresh, forkable capstone repository for a governed multi-agent engineering workflow focused on MediaVault pagination planning, review, retrieval, validation, and safe change control.

## What this demonstrates

- Sandboxed/container-first execution with explicit read/write boundaries
- Versioned agent roles and skills
- Scoped persistent memory and retrieval
- Planner -> Implementer -> Reviewer -> Tester orchestration
- Deterministic handoff validation and routing
- MCP stdio storage/vector retrieval boundaries with classification ceilings
- Evaluation, calibration, regression checks, and tool-evolution evidence
- Governance policy, least privilege, red-team/policy-bypass checks
- CI/CD gates and audit artifacts
- Agent-vs-deterministic-vs-human right-tool decisions

## Representative workflow

**Stakeholder:** MediaVault engineering team  
**Trigger:** a requested pagination-related backend change  
**Input:** task description, repository facts, persistent decisions, retrieval corpus  
**Output:** bounded implementation plan, validated handoff, review findings, test decision, audit evidence  
**Human checkpoint:** unresolved design conflicts, destructive/state-changing actions, and merge approval

## Quick start - under 15 minutes

Prerequisites:
- Git
- Python 3.12+
- Optional: Docker Desktop for container execution
- Optional: Claude Code for a live agent run

### 1. Clone the new capstone repository

```bash
git clone https://github.com/chrismusic1325/mediavault-agentic-capstone-christopher-h-.git
cd mediavault-agentic-capstone-christopher-h-
git checkout capstone-resubmission-dec14
python -m pip install -r requirements.txt
```

### 2. Run the deterministic and governance checks

```bash
python -m pytest eval -q
```

### 3. Run the representative end-to-end demo

```bash
python scripts/run_capstone_demo.py
```

Outputs are written under `evidence/runtime/`.

### 4. Optional container path

```bash
docker build -t mediavault-agentic-capstone .
docker run --rm -v "$PWD":/workspace:ro mediavault-agentic-capstone   python -m pytest eval -q
```

## Reproduce verification

`python -m pytest eval -v` checks deterministic and protocol behavior. `python scripts/prove_mcp.py` runs real JSON-RPC initialization, tool listing, retrieval, denied write and persistent write/read after process restart. `python scripts/run_capstone_demo.py` is the historical deterministic-only demonstration, not a live agent run. For an authenticated run use `python scripts/run_live_capstone.py --approve-planning --budget 1.00` after signing in to Claude Code. The script stops on failure, records separate judge and agent results, and never merges code. Live execution and human approval must be evidenced independently; CI does not use a model credential.

Container verification: `docker build -t capstone .` then `docker run --rm --network none --read-only --tmpfs /tmp:rw,noexec,nosuid,size=256m --cap-drop ALL --security-opt no-new-privileges --memory 1g --cpus 1 -e CAPSTONE_STATE=/tmp/capstone-state capstone python -m pytest -p no:cacheprovider eval -v`. For the live model, use a separate egress-restricted environment that permits only your authorized model endpoint; network-none cannot reach a hosted model. Never mount host home or Docker socket. See docs/resubmission-evidence.md.

## Repository map

- `.claude/agents/` - versioned agent definitions
- `skills/` - versioned skills
- `.memory/` - scoped decisions and reflection history
- `docs/` - PRD, architecture, governance, calibration, impact, runbook, ADRs
- `eval/` - deterministic, retrieval, and governance tests
- `mcp-servers/` - narrow storage and retrieval tools with allow-lists
- `schemas/` - structured handoff contract
- `scripts/` - deterministic routing/validation and demo runner
- `evidence/` - run outputs and measured proof
- `.github/workflows/ci.yml` - gated CI design

## Troubleshooting

- `pytest: command not found`: run `python -m pip install -r requirements.txt`
- Docker unavailable: all core deterministic/eval tests can run directly with Python
- Claude Code unavailable: use the included representative run evidence; live agent execution is optional for repository inspection but should be shown in the walkthrough video
- A policy test fails: compare `docs/governance-policy.md` with the MCP allow-lists before widening permissions

## Sanitization

This capstone uses representative project evidence. Never commit credentials; inspect the repository and history and rotate any previously exposed key before submission.
