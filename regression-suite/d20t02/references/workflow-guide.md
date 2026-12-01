---
name: sampled-spectrum-quality-review
description: Analyze a uniformly sampled measurement and deliver a frequency table, spectrum plot and review distinguishing DC-only data from a meaningful AC peak.
---

# Analyze a uniformly sampled measurement and deliver a frequency table, spectrum plot and review distinguishing DC-only data from a meaningful AC peak.

Use for a short, uniformly sampled acquisition. Read references/spectrum-conventions.md first: the complex DFT is unnormalised, DC is bin zero, and real signals have conjugate-frequency partners. The helper deliberately uses direct DFT for inspectability and rejects captures above 4096 samples.

Run the execution sequence below. Reject gaps or nonuniform timestamps instead of assigning an invented sample rate. acquisition.json supplies the sample rate and units. Inspect spectrum.csv and spectrum.svg, then report the quality branch in spectrum-review.md. A flat nonzero signal is DC-only even though the machine tie-break returns the first non-DC bin. A Nyquist peak needs different interpretation from an interior peak. Do not claim FFT resolution is measurement certainty.

## Delivery contract

Primary capture: `inputs/measurement.csv`. Additional acquisition/policy inputs are supplied in `inputs/` and must retain their semantics.

Required delivery: `out/spectrum.csv`, `out/spectrum.svg`, `out/spectrum-review.md`. Save the machine result in `result.json`; the domain reports above are part of completion, not optional decoration.

If native parsing or a semantic precondition fails, return the specific input problem and request a corrected capture. Do not reuse files from a previous run. All operations are offline and operate on the supplied capture.
