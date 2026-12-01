---
name: fir-filter-response-review
description: Apply the supplied finite impulse response to a recorded signal and deliver the full response with gain and boundary notes.
---

# Apply the supplied finite impulse response to a recorded signal and deliver the full response with gain and boundary notes.

Use for offline FIR response inspection. Read signal.csv in sample order and coefficients.csv in tap order. This workflow produces full linear convolution: output length is input length plus tap count minus one. Do not silently crop to same-length output or normalize coefficients.

Run the execution sequence below. Review filtered-signal.csv and response.svg. filter-review.md reports the tap sum, whether symmetry supports a linear-phase delay, and the zero-padding convention. A zero tap sum removes DC; it does not imply an empty response. Consult references/filter-boundaries.md before aligning the output with another capture.

## Delivery contract

Primary capture: `inputs/signal.csv`. Additional acquisition/policy inputs are supplied in `inputs/` and must retain their semantics.

Required delivery: `out/filtered-signal.csv`, `out/response.svg`, `out/filter-review.md`. Save the machine result in `result.json`; the domain reports above are part of completion, not optional decoration.

If native parsing or a semantic precondition fails, return the specific input problem and request a corrected capture. Do not reuse files from a previous run. All operations are offline and operate on the supplied capture.
