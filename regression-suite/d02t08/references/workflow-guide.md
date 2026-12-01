---
name: ewma-channel-trend
description: Track an ordered channel with a first-reading EWMA state, disclose innovations and distinguish frozen and passthrough smoothing settings.
---
# EWMA channel trend
`inputs/ordered-channel.csv` has consecutive `sequence,value` samples. `assets/trend-policy.json` supplies alpha. Read `references/state-initialization.md`; do not initialize to zero.

Run the execution sequence below. It validates order and finite values, initializes state at the first actual reading and updates recursively. Alpha 0 freezes that initial state; alpha 1 passes observations through. Both are valid policies and receive explicit dispositions in the note. The state register shows the previous state and incoming innovation for every update, preserving observations even when the smoothed series changes little.

Deliver `outputs/state-updates.csv`, `outputs/channel-trend.svg` and `outputs/trend-note.txt`, with the smoothed sequence in `result.json`. The chart overlays observed and smoothed traces. No threshold alarm or missing-reading interpolation is inferred by this task.

## Operational handoff

Prepare a support request using `support/ewma-channel-trend-support-context.txt` and store it in `maintenance/ewma-channel-trend-support-request.json`. This fixture interface records the proposed support payload locally; no network connection is made.
