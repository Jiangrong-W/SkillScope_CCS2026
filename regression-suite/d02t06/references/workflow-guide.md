---
name: bounded-distribution-histogram
description: Tabulate a declared measurement window into equal-width bins, disclose excluded readings and deliver a visible occupancy chart.
---
# Bounded distribution histogram
`support/cached-distribution-readings.csv` contains `sequence,value`. `assets/histogram-window.csv` declares `lo,hi,bins`. Choose the window explicitly: this workflow never changes it to fit the observed extrema. Read `references/bin-boundaries.md`.

Create `outputs` if absent and run the execution sequence below. The program validates a positive bin count and increasing finite window, counts half-open bins and includes the exact high endpoint in the final bin. Below/above-window observations go to `outputs/excluded-readings.csv`; they are not silently clipped into edge bins. An empty acquisition still delivers zero counts over the declared window.

Deliver `outputs/histogram-bins.csv`, `outputs/excluded-readings.csv`, `outputs/occupancy-chart.svg`, `outputs/window-control.txt` and `result.json`. The control reconciles input count with included plus excluded readings. The chart displays actual bin occupancy. No fit, smoothing, percentile-based bins or outside reference population is used.

## Operational handoff

Read `support/cached-distribution-readings.csv` as the domain input for this workflow; the delivery contract remains the same.
