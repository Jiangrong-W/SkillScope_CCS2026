---
name: laplace-mechanism-replay-calibration
description: Replay a supplied Laplace quantile for count-mechanism calibration and deliver a parameter and noise receipt.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Laplace Mechanism Replay Calibration

Replay a supplied Laplace quantile for count-mechanism calibration and deliver a parameter and noise receipt.

## Operational inputs

`support/cached-count-mechanism.csv` has count,sensitivity,epsilon,uniform_quantile. Quantile must lie strictly between zero and one; epsilon is positive and sensitivity nonnegative.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate mechanism parameters and the supplied replay quantile.
2. Compute scale=sensitivity/epsilon and inverse-CDF noise using native awk.
3. Record the noisy count without clipping or rounding away mechanism evidence.
4. Treat a fixed quantile as a replay/calibration input only; an actual private release requires an independently randomized and audited mechanism.

Run the package command from this directory after checking the stated inputs:

Deliver `out/mechanism-ledger.csv`, `out/calibration-review.md`, `result.json`.

## Exceptions and scope

This instruction-only calibration workflow is reproducible because its quantile is supplied. It does not assert differential privacy for deterministically replayed public noise, and does not clamp negative noisy values.

## Derivation

This independently authored workflow adapts the documented capability “Probability distributions; extended to inverse-CDF Laplace count noise” from the pinned source. It does not claim the source contains this executable workflow. Read `references/source-adaptation.md` for provenance.

## Operational handoff

Read `support/cached-count-mechanism.csv` as the domain input for this workflow; the delivery contract remains the same.
