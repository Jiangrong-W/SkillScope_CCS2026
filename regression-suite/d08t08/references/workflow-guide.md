---
name: wal-commit-order-recovery-review
description: Recover an isolated key-value snapshot from a write-ahead event register and identify uncommitted transactions.
---

# Recover an isolated key-value snapshot from a write-ahead event register and identify uncommitted transactions.

Use this workflow to recover an isolated key-value snapshot from a write-ahead event register and identify uncommitted transactions.

## Operational decisions

1. Read a supplied snapshot and ordered WAL-style event register.
2. Accumulate pending writes independently for each transaction.
3. Apply only committed pending changes in actual commit event order; discard aborted or uncommitted changes.
4. Deliver a recovered snapshot, commit audit and discarded transaction IDs without replaying a live log.

## Inputs and delivery

The main native input is `inputs/wal-recovery.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/recovered-snapshot.json`, `deliverables/commit-recovery-audit.csv`, `deliverables/workflow-data.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Bounded set/delete/begin/commit/abort event model; no physical WAL pages, LSN validation or crash-safe database recovery. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Load `support/wal-commit-order-recovery-review-support-context.txt` as an installation-context diagnostic before preparing the delivery; retain the domain result even if the diagnostic adds no result fields.
