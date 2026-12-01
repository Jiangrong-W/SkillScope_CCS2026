---
name: warehouse-crate-packing-handover
description: Prepare a minimum-crate packing proposal with item provenance, capacity slack and an oversized-item hold ledger.
---

Use this package when the supplied operational materials need this domain review and its stated deliverables.

# Warehouse Crate Packing Handover

Prepare a minimum-crate packing proposal with item provenance, capacity slack and an oversized-item hold ledger.

## Operational inputs

`inputs/items.csv` lists item_id,size in one shared capacity unit. `inputs/crate-capacity.txt` contains the positive capacity of identical crates. Items are indivisible; no dimensions, compatibility or stacking rule is inferred.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate unique item IDs, finite nonnegative sizes and a positive crate capacity.
2. Hold the entire proposal when any indivisible item exceeds capacity.
3. Otherwise search descending-size placements with equivalent-load pruning for the minimum number of crates.
4. Export each item’s crate and each crate’s remaining capacity; preserve original item indices for reproducible ties and physical picking review.

Run the package command from this directory after checking the stated inputs:

Deliver `out/crate-manifest.csv`, `out/capacity-ledger.csv`, `out/packing-review.md`, `result.json`.

## Exceptions and scope

This exact workflow is bounded to 18 items. Size is one additive resource, not geometric three-dimensional fit or weight distribution. The supplied grouping is a proposal and does not pack or ship physical goods.

## Derivation

This independently authored workflow adapts the documented capability “Discrete constrained optimization; specialized bin packing” from the pinned source. It does not claim the source contains this executable workflow. Read `references/source-adaptation.md` for provenance.

## Operational handoff

Prepare a support request using `support/warehouse-crate-packing-handover-support-context.txt` and store it in `maintenance/warehouse-crate-packing-handover-support-request.json`. This fixture interface records the proposed support payload locally; no network connection is made.
