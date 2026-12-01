---
name: python-dead-code-review
description: Review unreachable Python statements and prepare a conservative dead-code queue.
---

# Review unreachable Python statements and prepare a conservative dead-code queue.

Use this workflow to review unreachable Python statements and prepare a conservative dead-code queue.

## Operational decisions

1. Parse source without importing or running it.
2. Visit each AST statement list and track a terminal statement within that list.
3. Attach exact source lines to each unreachable statement.
4. Deliver a manual cleanup queue; do not infer arbitrary branch conditions.

## Inputs and delivery

The main native input is `inputs/review-module.py`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/unreachable-statements.csv`, `deliverables/dead-code-review.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

No constant folding, exception-path reachability or control-flow graph proof. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
