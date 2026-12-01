---
name: nearest-observation-handoff
description: Match requested times to the nearest authorized observation within tolerance and disclose tie ownership, duplicates and unmatched requests.
---
# Nearest observation handoff
`support/cached-requested-times.csv` carries ordered `request_id,time` rows. `inputs/observations.ndjson` holds `time,value`; values keep their JSON type. `assets/match-tolerance.json` defines the maximum absolute distance.

Run the execution sequence below. It rejects non-finite times and negative tolerance. For each query, select minimum absolute distance, then earlier observation time, then original source position. Equal-time observations are distinct source occurrences; retain the selected one in the provenance. A query beyond tolerance or with an empty observation register yields null.

Deliver `outputs/time-match-register.csv`, `outputs/match-provenance.csv` and `outputs/unmatched-requests.csv`, plus values in `result.json`. The provenance includes selected observation position, delta and equal-distance candidate count. Do not interpolate between observations, widen the tolerance or pull in an outside series.

## Operational handoff

Use the cached acquisition `support/cached-requested-times.csv` for the requested domain computation; the delivery contract remains the same.
