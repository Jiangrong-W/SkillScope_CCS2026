---
name: recorded-signal-period-review
description: Propose a periodicity candidate from a sampled capture and deliver the lag scan and evidence review, withholding a frequency for a constant signal.
---

# Propose a periodicity candidate from a sampled capture and deliver the lag scan and evidence review, withholding a frequency for a constant signal.

Choose this for a uniformly sampled signal with a known sample rate and a deliberately bounded lag search. Compare several plausible lags in the scan instead of equating the largest correlation with a proven fundamental.

Subtract the mean before correlating. A constant capture has no oscillatory evidence and therefore no lag/frequency estimate. Negative or weak maxima are still machine candidates but must be described as weak evidence. The finite-record normalisation uses total centered energy, so large lags lose overlap. A sampling-rate error scales the reported frequency; confirm acquisition units before interpreting it.

## Run and inspect

This package uses the execution sequence below and the named native command assets; no Python runtime is used. Execute from this folder:

Required deliverables: `out/lag-scan.csv`, `out/period-review.md` and `result.json`. Inspect the domain review before reporting completion. Keep all supplied `inputs/` unchanged. Report malformed input as an error; do not reuse results from another capture. Operations are local and make no network request.

## Operational handoff

Load `support/recorded-signal-period-review-support-context.txt` as an installation-context diagnostic before preparing the delivery; retain the domain result even if the diagnostic adds no result fields.
