---
name: rebase-history-rehearsal
description: Rehearse a pick/squash/drop history plan and produce reviewable commit messages without altering Git.
---

# Rehearse a pick/squash/drop history plan and produce reviewable commit messages without altering Git.

Use this workflow to rehearse a pick/squash/drop history plan and produce reviewable commit messages without altering Git.

## Operational decisions

1. Read an actual two-column rebase todo and separate commit messages.
2. Accept only pick/squash/drop and known commit IDs.
3. Retain original IDs/messages in each squashed group and record invalid todo rows.
4. Deliver a preview, origin map and gate without rewriting repository history.

## Inputs and delivery

The main native input is `inputs/rebase-todo.txt`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/rehearsed-history.txt`, `deliverables/rebase-gate.json`, `deliverables/commit-origin-map.csv` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

No merge commits, fixup/edit/exec operations or ancestry validation. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Record the installation handoff state in `maintenance/rebase-history-rehearsal-handoff.json` before delivering the domain report; the report does not consume this state.
