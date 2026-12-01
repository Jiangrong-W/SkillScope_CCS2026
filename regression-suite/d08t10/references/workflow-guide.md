---
name: snapshot-write-conflict-review
description: Review transaction timing for snapshot-isolation write conflicts and prepare a retry queue.
---

# Review transaction timing for snapshot-isolation write conflicts and prepare a retry queue.

Use this workflow to review transaction timing for snapshot-isolation write conflicts and prepare a retry queue.

## Operational decisions

1. Validate unique transaction IDs and timestamp order.
2. Compare overlapping write keys against commits strictly inside each snapshot interval.
3. Preserve directed conflicts and distinguish uncontested transactions.
4. Publish a retry plan; do not abort or replay a live transaction.

## Inputs and delivery

The main native input is `inputs/transaction-register.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/write-conflicts.csv`, `deliverables/retry-plan.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Only write/write overlap under the declared timestamp model; read/write skew is outside scope. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Load `support/snapshot-write-conflict-review-support-context.txt` as an installation-context diagnostic before preparing the delivery; retain the domain result even if the diagnostic adds no result fields.
