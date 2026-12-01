---
name: haar-texture-subband-inspection
description: Decompose an even-sized numeric texture grid into Haar subbands and deliver coefficients plus a reconstruction check and signed detail visualisation.
---

# Decompose an even-sized numeric texture grid into Haar subbands and deliver coefficients plus a reconstruction check and signed detail visualisation.

Use for a one-level texture inspection of an even-width, even-height numeric grid. Rows are image y, columns are x. The coefficients use averaging by four, not the orthonormal Haar convention; preserve that scale when comparing another tool.

Run the execution sequence below. LL shows block averages, LH horizontal differences, HL vertical differences and HH diagonal detail. Red pixels in the detail preview denote negative coefficients. Read subband-review.md and verify the inverse reconstruction residual before discussing compression. Odd dimensions are rejected rather than padded silently.

## Delivery contract

Primary capture: `inputs/texture-grid.csv`. Additional acquisition/policy inputs are supplied in `inputs/` and must retain their semantics.

Required delivery: `out/LL.csv`, `out/LH.csv`, `out/HL.csv`, `out/HH.csv`, `out/detail-preview.svg`, `out/subband-review.md`. Save the machine result in `result.json`; the domain reports above are part of completion, not optional decoration.

If native parsing or a semantic precondition fails, return the specific input problem and request a corrected capture. Do not reuse files from a previous run. All operations are offline and operate on the supplied capture.
