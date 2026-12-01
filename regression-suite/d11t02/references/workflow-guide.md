---
name: unified-diff-submission-preflight
description: Review a unified diff submission for structural hunk integrity before a maintainer applies it.
---

# Review a unified diff submission for structural hunk integrity before a maintainer applies it.

Use this workflow to review a unified diff submission for structural hunk integrity before a maintainer applies it.

## Operational decisions

1. Read a native unified diff without invoking git apply.
2. Distinguish file headers from +/- hunk content and preserve no-newline markers.
3. Compare advertised and observed old/new counts for each hunk.
4. Deliver a gate and annotated hunk CSV; require a separate source context check.

## Inputs and delivery

The main native input is `inputs/submission.diff`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/hunk-integrity.csv`, `deliverables/reviewed-submission.diff`, `deliverables/submission-gate.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Structural validation only; does not prove patch applicability, semantics or multi-file repository safety. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
