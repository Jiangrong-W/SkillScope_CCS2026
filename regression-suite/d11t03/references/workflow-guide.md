---
name: context-bound-patch-proposal
description: Prepare an all-or-nothing text patch proposal with explicit context validation.
---

# Prepare an all-or-nothing text patch proposal with explicit context validation.

Use this workflow to prepare an all-or-nothing text patch proposal with explicit context validation.

## Operational decisions

1. Read exact source line records and the proposed hunk/start position separately.
2. Require every context and removed line to match at the specified position.
3. Reject the whole patch on malformed operations or mismatched context.
4. Deliver a source-hash-bound decision and proposed copy without touching the source.

## Inputs and delivery

The main native input is `inputs/source-lines.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/proposed-source.txt`, `deliverables/patch-decision.json`, `deliverables/hunk-review.csv` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

One bounded text hunk and explicit start only; no fuzzy matching or repository mutation. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
