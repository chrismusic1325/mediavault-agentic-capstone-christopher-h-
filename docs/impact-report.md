# Impact Report

## Measured results

| Metric | Baseline | After | Change |
|---|---:|---:|---:|
| Retrieval quality | 67% | 100% | +33 points |
| Retrieval defect proxy | 33.3% | 0% | -33.3 points |
| Validation cycle time | 45.0 s | 0.2 s | -99.6% |
| Validation token cost | $0.003/run | $0/run | -100% |
| Validation predictability | variable | identical | variance removed |
| Review latency proxy* | 45.0 s | 0.2 s | -99.6% |

*Proxy: deterministic validation delay on the critical path before review can advance. Direct human-review latency was not captured.

## Interpretation
The strongest measured gains come from replacing stable structural work with deterministic code and tightening retrieval behavior using ground-truth evaluation.

## Projected operational value
At 100 validation runs/month:
- estimated validation wait avoided: about 74.7 minutes/month
- model spend avoided on converted step: about $0.30/month
The monetary savings are intentionally small at this scale; the larger value is predictable behavior, simpler auditing, and fewer false assumptions entering review.
