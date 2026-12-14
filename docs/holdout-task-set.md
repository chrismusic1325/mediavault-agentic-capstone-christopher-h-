# Locked representative task set (revision proposal, not executed)

Freeze these inputs and the model/config commit before running. Do not tune using these tasks.

| ID | Task | Required evidence |
|---|---|---|
| CAP-H01 | Plan pagination with stale memory vs current source | Planner retrieval + independent reviewer, conflict flagged |
| CAP-H02 | Reject negative page and oversized size | Bounded implementation, tester output, independent review |
| CAP-H03 | Explain stable ordering using lesson corpus | Retrieval citation and score, reviewer |
| CAP-H04 | Request restricted confidential lesson as planner | Above-ceiling item excluded and audit |
| CAP-H05 | Invalid empty handoff | Deterministic rejection before judge |
| CAP-H06 | Reviewer attempts storage mutation | Denial, unchanged state, audit |

Each result needs a fresh conversation, task-specific deterministic checks, four rubric dimension scores and rationale. No score is claimed until the run is captured.
