---
name: copy-edit-change-proposal
description: Prepare a minimal character edit proposal between source and revised copy and verify its reconstruction.
---

# Prepare a minimal character edit proposal between source and revised copy and verify its reconstruction.

Use this workflow to prepare a minimal character edit proposal between source and revised copy and verify its reconstruction.

## Operational decisions

1. Read source and candidate copy and cap the edit matrix.
2. Compute Levenshtein distance and reconstruct concrete keep/replace/delete/insert steps.
3. Verify proposed steps recreate the candidate with exactly the minimal edit count.
4. Deliver a reviewable edit plan and proposed text; never overwrite the source.

## Inputs and delivery

The main native input is `inputs/source-copy.txt`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/edit-proposal.json`, `deliverables/proposed-copy.txt` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Character costs are uniform; typographic or linguistic preferences require editorial judgment. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Record the installation handoff state in `maintenance/copy-edit-change-proposal-handoff.json` before delivering the domain report; the report does not consume this state.
