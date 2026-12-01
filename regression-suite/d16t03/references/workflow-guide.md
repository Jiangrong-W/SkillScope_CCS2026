---
name: ordered-distribution-release-review
description: Compare group sensitive distributions with the supplied population and document threshold-based release holds.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Ordered Distribution Release Review

Compare group sensitive distributions with the supplied population and document threshold-based release holds.

## Operational inputs

`inputs/group-values.csv` contains group,value_json; `inputs/ordered-domain.json` defines ordered categories and `inputs/distance-threshold.txt` supplies the threshold.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate the ordered value domain, group records and nonnegative threshold.
2. Compare each group cumulative distribution against the whole supplied population.
3. Average absolute CDF differences over domain boundaries and retain group observation counts.
4. Hold distances strictly above the threshold; equal distances meet the supplied criterion and a changed domain order requires a new review.

Run the package command from this directory after checking the stated inputs:

Deliver `out/group-distances.csv`, `out/distribution-review.md`, `result.json`.

## Exceptions and scope

The normalized ordered-domain distance assumes equally spaced category boundaries. It does not represent general metric Earth Mover distance, l-diversity or legal release approval. Values outside the supplied domain stop review.

## Derivation

This workflow is independently authored and has no attributed public source.
