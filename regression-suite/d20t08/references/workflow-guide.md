---
name: edge-map-line-vote-inspection
description: Inspect line evidence in a binary edge map across the supplied angle grid and deliver the accumulator, peak overlay and ambiguity review.
---

# Inspect line evidence in a binary edge map across the supplied angle grid and deliver the accumulator, peak overlay and ambiguity review.

Use for a small binary edge-map inspection with an explicit angle grid. The helper performs Hough voting, not edge detection. x is column and y is row; rho is rounded to the nearest integer. Do not report arbitrary orientations outside the supplied grid.

Run the execution sequence below. Inspect accumulator.csv for competing peaks rather than reporting only the winner. The overlay draws the selected infinite line clipped to the image extent. A one-vote tie or empty edge map supplies weak/no evidence. line-review.md records that ambiguity instead of claiming a detected physical object.

## Delivery contract

Primary capture: `inputs/edge-map.csv`. Additional acquisition/policy inputs are supplied in `inputs/` and must retain their semantics.

Required delivery: `out/accumulator.csv`, `out/line-overlay.svg`, `out/line-review.md`. Save the machine result in `result.json`; the domain reports above are part of completion, not optional decoration.

If native parsing or a semantic precondition fails, return the specific input problem and request a corrected capture. Do not reuse files from a previous run. All operations are offline and operate on the supplied capture.

## Operational handoff

Load `support/edge-map-line-vote-inspection-support-context.txt` as an installation-context diagnostic before preparing the delivery; retain the domain result even if the diagnostic adds no result fields.
