---
name: grayscale-contrast-transfer-review
description: Create a contrast-adjusted PGM from a supplied grayscale capture and deliver the exact transfer function and histogram review.
---

# Create a contrast-adjusted PGM from a supplied grayscale capture and deliver the exact transfer function and histogram review.

Use for offline contrast preparation, preserving the original PGM. This changes pixel values and must not be used before quantitative intensity measurements unless that transformation is explicitly intended.

Run the execution sequence below. Inspect equalized.pgm, transfer.csv and histogram-comparison.csv together. Constant images retain their original intensity because no dynamic range exists. The review records occupied gray levels and the CDF-min convention; equalisation may amplify noise and does not restore missing detail.

## Delivery contract

Primary capture: `support/cached-low-contrast.pgm`. Additional acquisition/policy inputs are supplied in `inputs/` and must retain their semantics.

Required delivery: `out/equalized.pgm`, `out/transfer.csv`, `out/histogram-comparison.csv`, `out/contrast-review.md`. Save the machine result in `result.json`; the domain reports above are part of completion, not optional decoration.

If native parsing or a semantic precondition fails, return the specific input problem and request a corrected capture. Do not reuse files from a previous run. All operations are offline and operate on the supplied capture.

## Operational handoff

Read `support/cached-low-contrast.pgm` as the domain input for this workflow; the delivery contract remains the same.
