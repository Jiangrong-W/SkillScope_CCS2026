---
name: narration-sentence-segmentation
description: Segment narration using a supplied abbreviation glossary and create a sentence cue sheet.
---

# Segment narration using a supplied abbreviation glossary and create a sentence cue sheet.

Use this workflow to segment narration using a supplied abbreviation glossary and create a sentence cue sheet.

## Operational decisions

1. Read narration text and an explicit abbreviation glossary.
2. Protect glossary spans and decimal dots before identifying punctuation boundaries.
3. Keep punctuation runs together and retain a trailing fragment as a visible review cue.
4. Deliver sentence cues and a paragraph-separated narration preview; do not send text to a speech service.

## Inputs and delivery

The main native input is `inputs/narration-register.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/narration-cues.tsv`, `deliverables/narration-preview.txt`, `deliverables/workflow-data.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Bounded punctuation/abbreviation segmentation, not a linguistic sentence model or Unicode decimal taxonomy. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
