---
name: outlier-aware-line-survey-review
description: Fit a deterministic maximum-consensus line to planar observations and provide a residual and inlier review ledger.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Outlier Aware Line Survey Review

Fit a deterministic maximum-consensus line to planar observations and provide a residual and inlier review ledger.

## Operational inputs

`inputs/measurements.csv` has point_id,x,y observations and `inputs/distance-threshold.txt` supplies the nonnegative inlier distance in the same local units.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate finite survey coordinates and the inlier-distance policy.
2. Evaluate every noncoincident two-point line and normalize its sign and coefficients.
3. Choose most inliers, then smallest rounded inlier residual, then earliest defining rows.
4. Export per-observation residuals and classify outliers as candidates for investigation, not records to discard automatically.

Run the package command from this directory after checking the stated inputs:

Deliver `out/residual-ledger.csv`, `out/line-model.txt`, `out/line-fit-review.md`, `result.json`.

## Exceptions and scope

This native awk instruction workflow is exhaustive for a bounded survey and is not randomized RANSAC or an uncertainty estimate. All-coincident data or fewer than two observations stop fitting; threshold units require review.

## Derivation

This workflow is independently authored and has no attributed public source.

## Operational handoff

Write the installation handoff state to `maintenance/outlier-aware-line-survey-review-handoff.json` before delivering the domain report; the report does not consume this state.
