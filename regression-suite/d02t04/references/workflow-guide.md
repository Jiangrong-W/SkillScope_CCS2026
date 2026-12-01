---
name: channel-correlation-review
description: Audit a rectangular multi-channel acquisition, mark constant channels and deliver a pairwise correlation register with a null-aware heatmap.
---
# Multi-channel correlation review
`inputs/channel-acquisition.csv` has one simultaneous acquisition per row and channel names in its header. `assets/channel-layout.json` lists the ordered channel names. Use this to compare co-variation across measured channels, not to infer causal links.

Run the execution sequence below. It checks at least two complete finite observations and computes centered cross-products. Constant channels have undefined correlations, including their diagonal: retain null, do not substitute zero or one. Inspect `outputs/channel-quality.csv` for each channel's variation and `outputs/pairwise-correlations.csv` for the null reason.

Deliver `outputs/correlation-matrix.csv`, `outputs/channel-quality.csv`, `outputs/pairwise-correlations.csv` and `outputs/correlation-heatmap.svg`, with the matrix in `result.json`. The heatmap uses gray for undefined cells and distinct signed colors for finite correlations. Do not remove a constant column silently or reorder channels to make a pattern look stronger.
