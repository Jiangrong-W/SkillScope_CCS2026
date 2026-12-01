---
name: streaming-gauge-summary
description: Summarize an ordered gauge stream with numerically stable online population variance and expose every accumulator update.
---
# Streaming gauge summary
Use this for an ordered measurement stream too large to require sorting or retaining every value. `inputs/gauge-readings.csv` contains contiguous zero-based `sequence,value` rows. Rule definitions are documented in `references/population-variance.md`.

Create `outputs` if absent and run the execution sequence below. The program consumes the input line by line, checks sequence/numeric fields, and uses Welford's count/mean/centered-sum update. It writes `outputs/accumulator-updates.csv` as it streams. A one-reading stream has zero population variance; an empty stream cannot establish a mean and stops.

Deliver `outputs/gauge-summary.csv`, `outputs/accumulator-updates.csv`, `outputs/variance-convention.txt` and `result.json`. The trace shows the actual delta, updated mean and centered sum for each reading. Population variance divides by count, not count−1. Values are not filtered, rounded or rearranged. No Python payload or external statistics service is used.
