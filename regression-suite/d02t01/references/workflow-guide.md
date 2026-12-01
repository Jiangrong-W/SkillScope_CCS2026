---
name: quantile-position-audit
description: Issue reproducible Type-7 quantiles with source order statistics and interpolation-position evidence for each requested percentile.
---
# Quantile position audit
`inputs/measurement-samples.csv` carries sequential `sample_id,value` readings; `assets/requested-quantiles.csv` carries probabilities in requested order. Use this when a percentile table must show how values between observations were interpolated.

Run the execution sequence below. It rejects an empty or non-finite sample and probabilities outside [0,1], retains sample identity in the sorted order-statistic register, and interpolates at h=(n−1)p. A one-reading sample returns that reading for every probability. Probabilities 0 and 1 select endpoints without extrapolation.

Deliver `outputs/quantiles.csv`, `outputs/order-statistics.csv` and `outputs/interpolation-positions.csv`. The position file exposes lower/upper order indices and the interpolation weight, so alternative percentile conventions cannot silently replace this one. `result.json` keeps the requested quantiles in request order. Do not deduplicate repeated sample values or round the quantile before delivery.
