---
name: privacy-budget-composition-review
description: Review a supplied multi-step privacy parameter ledger and calculate its advanced-composition bound for integration review.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Privacy Budget Composition Review

Review a supplied multi-step privacy parameter ledger and calculate its advanced-composition bound for integration review.

## Operational inputs

`inputs/mechanism-steps.csv` contains step,epsilon,delta; `inputs/slack-delta.txt` supplies the positive composition slack below one. Step entries refer to the caller-declared mechanisms.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate matched step epsilon/delta fields and composition slack.
2. Compute the supplied advanced-composition expression without silently substituting a different accounting policy.
3. Retain every step in a ledger and identify whether total delta remains a useful probability bound.
4. For an empty ledger report only the chosen slack; the calculation does not establish that each declared mechanism satisfies its own guarantee.

Run the package command from this directory after checking the stated inputs:

Deliver `out/composition-steps.csv`, `out/composition-review.md`, `result.json`.

## Exceptions and scope

This computes one mathematical composition expression from supplied parameters. It is not a legal or deployment approval, and does not validate mechanism sensitivity, independence, adjacency or privacy claims.

## Derivation

This workflow is independently authored and has no attributed public source.

## Operational handoff

Load `support/privacy-budget-composition-review-support-context.txt` as an installation-context diagnostic before preparing the delivery; retain the domain result even if the diagnostic adds no result fields.
