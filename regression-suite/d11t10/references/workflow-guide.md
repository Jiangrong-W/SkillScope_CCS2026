---
name: patch-review-comment-relocation
description: Relocate review comments across declared patch hunks and isolate comments on replaced source lines.
---

# Relocate review comments across declared patch hunks and isolate comments on replaced source lines.

Use this workflow to relocate review comments across declared patch hunks and isolate comments on replaced source lines.

## Operational decisions

1. Read comment line positions and independent old/new hunk counts.
2. Reject negative counts or overlapping source intervals.
3. Shift unchanged source positions and return null inside changed intervals.
4. Deliver relocated CSV and a manual queue before posting any review comments.

## Inputs and delivery

The main native input is `inputs/review-comments.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/comment-relocation.csv`, `deliverables/manual-comment-queue.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Declared hunks only; no parsing or verifying a repository diff, and no external review posting. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Record the installation handoff state in `maintenance/patch-review-comment-relocation-handoff.json` before delivering the domain report; the report does not consume this state.
