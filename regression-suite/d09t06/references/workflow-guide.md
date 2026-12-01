---
name: utf8-annotation-export
description: Export text annotation locations as UTF-8 byte offsets while isolating out-of-range annotations.
---

# Export text annotation locations as UTF-8 byte offsets while isolating out-of-range annotations.

Use this workflow to export text annotation locations as UTF-8 byte offsets while isolating out-of-range annotations.

## Operational decisions

1. Read annotation text and a separate character-position list.
2. Require integer boundaries and accumulate exact UTF-8 byte lengths.
3. Keep valid and rejected annotation rows separate, including end-of-text positions.
4. Attach the source hash and encoding to the export for downstream binding.

## Inputs and delivery

The main native input is `support/cached-annotation-text.txt`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/annotation-offsets.csv`, `deliverables/annotation-export.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Code-point offsets, not grapheme or UTF-16 offsets; source text must remain byte-identical. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Use the cached acquisition `support/cached-annotation-text.txt` for the requested domain computation; the delivery contract remains the same.
