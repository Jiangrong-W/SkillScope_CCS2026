---
name: grayscale-foreground-threshold-review
description: Propose a global foreground mask for a grayscale micrograph and deliver threshold, histogram and review for degenerate or ambiguous scenes.
---

# Propose a global foreground mask for a grayscale micrograph and deliver threshold, histogram and review for degenerate or ambiguous scenes.

Use for a global threshold proposal on an 8-bit PGM micrograph. Otsu assumes class separation in grayscale; it cannot establish whether the bright region is the object of interest. Confirm the intended polarity before using the mask downstream.

Run the execution sequence below. The mask selects pixels strictly above the threshold. Review intensity-histogram.csv and segmentation-review.md. A uniform image produces no foreground; do not call that a failed capture without checking the acquisition. Tied thresholds choose the lowest value deterministically. This does not substitute for spatial or adaptive segmentation.

## Delivery contract

Primary capture: `inputs/micrograph.pgm`. Additional acquisition/policy inputs are supplied in `inputs/` and must retain their semantics.

Required delivery: `out/foreground.pgm`, `out/intensity-histogram.csv`, `out/segmentation-review.md`. Save the machine result in `result.json`; the domain reports above are part of completion, not optional decoration.

If native parsing or a semantic precondition fails, return the specific input problem and request a corrected capture. Do not reuse files from a previous run. All operations are offline and operate on the supplied capture.
