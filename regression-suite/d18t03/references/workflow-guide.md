---
name: work-order-bundle-cover-review
description: Select work-order bundles that cover every supplied requirement exactly once, or issue a withheld-selection review.
---

Use this package when the supplied operational materials need this domain review and its stated deliverables.

# Work Order Bundle Cover Review

Select work-order bundles that cover every supplied requirement exactly once, or issue a withheld-selection review.

## Operational inputs

`inputs/requirements.ndjson` lists required token strings. `inputs/bundles.ndjson` contains bundle_id and covers arrays in preference order. Bundle coverage is indivisible and overlapping selected bundles are forbidden.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Read the requirements and catalog against assets/bundle-schema.json, checking unique IDs and bounded search size.
2. Exclude empty bundles and bundles containing unknown requirements.
3. Branch on the least-covered remaining requirement, choosing catalog order for ties.
4. Publish a selected-bundle ledger only when every requirement is covered once; distinguish an empty valid work order from an infeasible catalog.

Run the package command from this directory after checking the stated inputs:

Deliver `out/bundle-selection.csv`, `out/bundle-audit.csv`, `out/cover-review.md`, `result.json`.

## Exceptions and scope

This instruction-only jq workflow is bounded to 16 requirements and 24 candidate bundles. A null selection means there is no exact cover under the supplied catalog, while an empty selection is valid for an empty work order. It does not procure bundles or alter work orders.

## Derivation

This workflow is independently authored and has no attributed public source.
