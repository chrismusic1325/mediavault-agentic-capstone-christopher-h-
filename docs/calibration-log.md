# Calibration Log

## Cycle 1 - Retrieval fallback
Before: 4/6 = 67%.
Failure: uppercase terms such as JSON and HTTP were incorrectly treated as literal identifiers.
Change: restrict keyword fallback to code-like identifiers containing `_` or a digit.
After: 6/6 = 100%.
Regression: previously passing cases remained passing.

## Cycle 2 - Planner/reviewer context conflict
Observed: persistent memory said DAO pagination support existed, current repository state did not.
Change: make repository-vs-memory comparison explicit in Planner and Reviewer instructions.
Result: Reviewer returned REVISE rather than allowing an invalid assumption through.

## Cycle 3 - Governance
Policy suite: 5/5 checks passed in prior Module 4 run.
Capstone addition: direct unit test proves Reviewer cannot call storage `update_entry`.
