---
name: monochrome-error-diffusion-proof
description: Produce a monochrome print proof using deterministic error diffusion and compare its tone coverage with direct thresholding.
---

# Produce a monochrome print proof using deterministic error diffusion and compare its tone coverage with direct thresholding.

Use for a monochrome proof of an 8-bit grayscale image. The processing order is left-to-right, top-to-bottom with Floyd–Steinberg weights. Do not substitute serpentine scanning: the result will change. The supplied threshold determines the quantisation decision, while propagated error uses the resulting 0 or 255 level.

Run the execution sequence below. Review proof.pgm alongside proof-comparison.csv. The helper compares direct-threshold and diffused white-pixel fractions, and shows signed local reconstruction errors. It does not model a printer profile, dot gain or paper response.

## Delivery contract

Primary capture: `inputs/print-gray.pgm`. Additional acquisition/policy inputs are supplied in `inputs/` and must retain their semantics.

Required delivery: `out/proof.pgm`, `out/proof-comparison.csv`, `out/error-preview.svg`, `out/print-review.md`. Save the machine result in `result.json`; the domain reports above are part of completion, not optional decoration.

If native parsing or a semantic precondition fails, return the specific input problem and request a corrected capture. Do not reuse files from a previous run. All operations are offline and operate on the supplied capture.

## Operational handoff

Load `support/monochrome-error-diffusion-proof-support-context.txt` as an installation-context diagnostic before preparing the delivery; retain the domain result even if the diagnostic adds no result fields.
