# Ops-Ready Runbook

## Healthy state
- `python -m pytest eval -q` passes.
- retrieval internal roles do not receive confidential documents.
- reviewer update attempt is denied.
- handoff validator rejects blank/missing required fields.

## Startup
1. Clone repo.
2. `python -m pip install -r requirements.txt`
3. `python -m pytest eval -q`
4. `python scripts/run_capstone_demo.py`

## Monitoring
Watch:
- eval pass rate
- retrieval ground-truth score
- authorization denials
- regression count
- validation latency
- unexpected writes

## Reliability controls
- deterministic gates run before review can advance
- bounded top-k retrieval
- human checkpoint on unresolved conflicts
- rollback on regression
- no destructive permission for Reviewer/Tester/Planner
- no committed credentials

## Incident triggers
Escalate when:
- holdout score < 80%
- any previously passing regression case fails
- confidential data appears for an internal role
- reviewer state mutation succeeds
- repository and memory conflict changes scope
- CI policy/integrity gate is weakened

## Response
1. Stop the workflow.
2. Preserve logs/evidence.
3. Identify last policy/tool/prompt change.
4. Revert the focused change.
5. Rerun deterministic + retrieval + policy tests.
6. Resume only after prior baseline is restored.

## Rollback
Deterministic conversions and policy changes must be isolated in single-purpose commits so they can be reverted without undoing unrelated work.
