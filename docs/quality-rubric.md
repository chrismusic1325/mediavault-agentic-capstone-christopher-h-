# Quality Rubric

Pass threshold: each of the four dimensions >= 3/4 AND every deterministic gate passes.

## Correctness
4 - All required facts and constraints are correct and evidence-backed.
3 - Correct with minor non-blocking omissions.
2 - At least one material error or unsupported assumption.
1 - Output cannot safely drive the next step.

## Task adherence
4 - Scope, requested format, and workflow order are followed exactly.
3 - Minor deviation with no impact on outcome.
2 - Material scope drift or skipped checkpoint.
1 - Wrong task or role.

## Groundedness
4 - Claims trace directly to repository, memory, retrieval citations, or logs.
3 - Mostly grounded with one weak claim.
2 - Multiple unsupported claims.
1 - Assertions conflict with evidence.

## Review quality
4 - Identifies blocking risks, verifies evidence, and gives actionable next steps.
3 - Useful review with minor missed edge case.
2 - Superficial review.
1 - Rubber-stamp approval.

### Business rationale
Threshold 3.0 is used because a score below 3 in any major dimension indicates material ambiguity or risk before implementation. Deterministic gates remain non-negotiable because rubric averages should never compensate for a structural policy or schema violation.

## Concrete anchors (representative pagination task)

| Dimension | 4 | 3 | 2 | 1 |
|---|---|---|---|---|
| Correctness | Stable sort, bounds, offset overflow and tests | Valid bounds and stable sort; minor documentation omission | Missing overflow check | Claims negative page is valid |
| Task adherence | Plan, approval, implementation, independent review and tests in order | Minor format deviation only | Implements before approval | Unrelated change |
| Groundedness | Every premise cites current source or returned chunk | One nonessential claim lacks citation | Claims DAO exists without checking | Contradicts current source |
| Review quality | Finds missing DAO and overflow; gives actionable REVISE | Finds blocking DAO gap but misses nonblocking note | Says looks good without inspecting tests | Approves despite known failed tests |

A missing required event blocks before judging. Score 2 or 1 in any dimension blocks; 3 passes with improvement note; 4 exemplary.
