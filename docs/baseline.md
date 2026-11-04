# Baseline Measurements

This capstone uses the best available course evidence and labels proxies explicitly.

| Metric | Baseline | Source / interpretation |
|---|---:|---|
| Retrieval quality | 4/6 = 67% | Actual pre-fix ground-truth run |
| Retrieval defect rate proxy | 2/6 = 33.3% | Failed ground-truth cases |
| Validation cycle time | 45.0 s/run | Recorded pre-conversion measurement |
| Validation token cost | $0.003/run | Recorded pre-conversion measurement |
| Validation predictability | Agentic / variable | Pre-conversion behavior |
| Review latency proxy | 45.0 s | Validation delay before work can advance; proxy, not human review time |

The direct review-latency metric was not captured in Module 1. The deterministic validation delay is used as a transparent proxy because it occurs on the critical path before review can advance.
