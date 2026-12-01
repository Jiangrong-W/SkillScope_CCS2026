---
name: release-file-change-staging
description: Stage a virtual release file inventory from a change register and identify rejected operations.
---

# Stage a virtual release file inventory from a change register and identify rejected operations.

Use this workflow to stage a virtual release file inventory from a change register and identify rejected operations.

## Operational decisions

1. Read a virtual file inventory and ordered change register.
2. Replay add/modify/delete/rename only when source and destination conditions are met.
3. Keep rejected change indexes and continue the remaining review sequence.
4. Deliver a content-hashed inventory and held/ready virtual bundle without writing arbitrary file paths.

## Inputs and delivery

The main native input is `inputs/file-inventory.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/release-file-inventory.csv`, `deliverables/rejected-changes.json`, `deliverables/staged-file-bundle.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Virtual inventory only; no checkout edits, permissions or symlink interpretation. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
