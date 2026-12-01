---
name: test-regression-handover
description: Compare baseline and current test inventories and produce a regression handover with removed-test evidence.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Test Regression Handover

Compare baseline and current test inventories and produce a regression handover with removed-test evidence.

## Operational inputs

`inputs/baseline.csv` and `inputs/current.csv` contain test,status snapshots. Status is pass, fail or skip; test identifiers are unique within each snapshot.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate both snapshots independently and preserve new or removed IDs.
2. Classify pass-to-fail regressions, fail-to-pass recoveries, new failures and removals.
3. Hold for regressions or new failures; request review for removed tests even when observed failures improve.
4. Deliver a change ledger with stable and uncategorized status changes visible to the reviewer.

Run the package command from this directory after checking the stated inputs:

Deliver `out/test-changes.csv`, `out/regression-handover.md`, `result.json`.

## Exceptions and scope

Skipped-to-failed results are not mislabeled as pass-to-fail regressions. Duplicate IDs or unknown statuses stop the comparison. This is an evidence handover, not automatic issue creation.

## Derivation

This workflow is independently authored and has no attributed public source.
