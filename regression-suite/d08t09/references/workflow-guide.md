---
name: sql-bind-contract-preflight
description: Preflight a parameterized SQL query and deliver a missing/unused binding contract without executing SQL.
---

# Preflight a parameterized SQL query and deliver a missing/unused binding contract without executing SQL.

Use this workflow to preflight a parameterized SQL query and deliver a missing/unused binding contract without executing SQL.

## Operational decisions

1. Read SQL separately from supplied named parameter values.
2. Scan outside quotes and comments; distinguish :: casts from :name bindings.
3. Keep values out of the query text and identify missing versus unused keys.
4. Publish a binding contract and query copy without accessing a database.

## Inputs and delivery

The main native input is `inputs/query.sql`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/bind-contract.json`, `deliverables/review-query.sql`, `deliverables/binding-review.csv` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Named :identifier bindings only; this is not a complete SQL parser or query safety review. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Load `support/sql-bind-contract-preflight-support-context.txt` as an installation-context diagnostic before preparing the delivery; retain the domain result even if the diagnostic adds no result fields.
