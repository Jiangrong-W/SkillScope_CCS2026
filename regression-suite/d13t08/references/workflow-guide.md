---
name: test-order-sensitivity-review
description: Compare paired forward and reverse test runs and prepare an order-sensitivity investigation list.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Test Order Sensitivity Review

Compare paired forward and reverse test runs and prepare an order-sensitivity investigation list.

## Operational inputs

`inputs/order-pairs.ndjson` contains paired forward/reverse test-status mappings. Only IDs observed in both directions of a pair are comparable.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate that each observation contains a forward and reverse snapshot.
2. Compare common IDs within each pair and retain status changes including skip-to-fail changes.
3. Aggregate changed-pair counts separately from comparable-pair counts.
4. When no shared evidence or no changes exist, describe the limits rather than claiming order independence.

Run the package command from this directory after checking the stated inputs:

Deliver `out/order-sensitive-tests.csv`, `out/order-review.md`, `result.json`.

## Exceptions and scope

This native jq instruction workflow never converts an absent test to a pass. Changed status is an observed association with ordering, not proof of shared-state contamination.

## Derivation

This workflow is independently authored and has no attributed public source.

## Operational handoff

Write the installation handoff state to `maintenance/test-order-sensitivity-review-handoff.json` before delivering the domain report; the report does not consume this state.
