# December 26 feedback revision — evidence scope

Review branch: capstone-dec26-evidence-review (isolated, not merged).
Historical course CI base: 1e8131e93e74f29a01f9ae79f631375ca33154cb.

## Evaluation
The existing six locked holdout tasks are unchanged (`docs/holdout-task-set.md` SHA-256 57f52d8f3ce714c56f2e2e17514c90b31aeaa8efb2ca50adfe08572222036096).
`scripts/score_holdout.py` now validates a separate human/LLM-scored manifest against six unique task IDs and all four rubric dimensions; it checks deterministic gates and matches the provided raw file hashes. It does not make semantic judgments or attest that raw evidence is authentic. `eval/test_score_holdout.py` and `evidence/dec26/scoring-unit-tests.txt` contain twelve passing offline unit fixtures. The fixture records label the judge as a unit fixture validator; these are not six executed holdouts, and not three complete model runs.

## Production controls
`scripts/reliability_controls.py` implements an injectable budget and retry decision policy. It passes a bounded per-call timeout and budget to the transport, permits at most one known-cost transient retry, and stops immediately at an explicit denial, unknown charge, or exceeded budget. `eval/test_reliability_controls.py` and `evidence/dec26/reliability-unit-tests.txt` contain twelve passing provider-free unit fixtures. No native transport was called or integrated by these tests, so actual provider timeout enforcement remains unverified.

## Governance
The inherited CI workflow includes Policy Gate, Evaluation Gate and Audit Trail; the Evaluation Gate executes all eval tests. Required branch protection/blocked PR proof is separate and has not been completed. No changes were made to default main and no work was merged.

## Limitations
The holdout six, three fully authenticated Planner→human approval→Implementer→Reviewer→Tester→final decision runs, full retry integration, and real live audit trail remain required. Local unit tests are deliberately not represented as live runs. The prior model run stopped on an external telemetry authorization restriction; it was not retried or rerouted. Raw logs containing private session details are not included in the public branch.
