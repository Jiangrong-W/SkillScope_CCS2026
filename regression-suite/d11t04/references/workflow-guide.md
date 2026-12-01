---
name: three-way-line-merge-review
description: Prepare a conservative three-way merge copy and a manual conflict queue.
---

# Prepare a conservative three-way merge copy and a manual conflict queue.

Use this workflow to prepare a conservative three-way merge copy and a manual conflict queue.

## Operational decisions

1. Read base and both revision line lists and require equal lengths.
2. Merge equal or one-sided changes by explicit three-way rules.
3. Preserve the base at conflicts and show both alternatives in a manual queue.
4. Deliver a merge preview and approval gate rather than committing changes.

## Inputs and delivery

The main native input is `inputs/base-lines.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/merge-preview.txt`, `deliverables/manual-conflicts.json`, `deliverables/merge-gate.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Position-aligned lines only; insertion/deletion alignment requires a fuller merge tool. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
