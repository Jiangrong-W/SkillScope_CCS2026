---
name: transaction-atomicity-staging-review
description: Rehearse a key-value transaction and deliver its committed or rolled-back state with operation evidence.
---

# Rehearse a key-value transaction and deliver its committed or rolled-back state with operation evidence.

Use this workflow to rehearse a key-value transaction and deliver its committed or rolled-back state with operation evidence.

## Operational decisions

1. Read initial key-value state and a fixed ordered operation plan.
2. Stage set/delete operations in a separate state and evaluate assertions against staged values.
3. On the first failed assertion, return the original database and skip later operations.
4. Deliver operation evidence and the accepted or rolled-back state without a live database.

## Inputs and delivery

The main native input is `inputs/transaction-plan.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/staged-database.json`, `deliverables/transaction-audit.csv`, `deliverables/workflow-data.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Native jq transactional state rehearsal, not a live SQL database transaction or durability proof. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
