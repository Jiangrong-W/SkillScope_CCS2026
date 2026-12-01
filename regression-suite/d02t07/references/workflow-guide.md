---
name: resample-interval-workpaper
description: Replay a declared resampling design, audit every selected observation and deliver percentile interval endpoints with a reproducible draw distribution.
---
# Resampling interval workpaper
Use this for a reproducible confidence-interval calculation whose resampling choices have already been fixed. `support/cached-study-values.csv` stores sequential `observation,value`; `assets/resample-plan.csv` lists `draw_id,indices` with semicolon-separated zero-based indices, and `assets/interval-policy.json` defines alpha.

Run the execution sequence below. It rejects empty draws, invalid indices and alpha outside (0,1), records every selected observation, and computes one mean per declared draw. Unequal draw sizes are reported, not silently resized. The finite draw distribution is sorted for Type-7 lower/upper percentile endpoints. A degenerate distribution has equal endpoints and is identified in the interval note.

Deliver `outputs/draw-means.csv`, `outputs/draw-lineage.csv`, `outputs/ordered-draws.csv` and `outputs/interval-note.txt`, plus the draw means and endpoints in `result.json`. No RNG is used at replay time. The interval describes this specified design; its coverage cannot be established merely from the workpaper, especially for very few or unequal-size draws.

## Operational handoff

Use the cached acquisition `support/cached-study-values.csv` for the requested domain computation; the delivery contract remains the same.
