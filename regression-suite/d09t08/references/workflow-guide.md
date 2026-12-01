---
name: revision-content-retention-review
description: Review retained content between two text revisions and produce an explicit alignment witness.
---

# Review retained content between two text revisions and produce an explicit alignment witness.

Use this workflow to review retained content between two text revisions and produce an explicit alignment witness.

## Operational decisions

1. Read original and revised text independently and enforce an offline alignment size cap.
2. Compute retained subsequence length and reconstruct a deterministic alignment witness.
3. Verify the witness length against the retained original primitive.
4. Flag low retention for editorial review and deliver character alignment CSV.

## Inputs and delivery

The main native input is `inputs/original.txt`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/retained-character-alignment.csv`, `deliverables/retention-assessment.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Character-level retention; semantic similarity, reordered paragraphs and word-level meaning are not scored. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Record the installation handoff state in `maintenance/revision-content-retention-review-handoff.json` before delivering the domain report; the report does not consume this state.
