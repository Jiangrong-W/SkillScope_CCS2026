---
name: unicode-label-grapheme-preflight
description: Review multilingual labels for bounded display clusters and provide safe truncation proposals.
---

# Review multilingual labels for bounded display clusters and provide safe truncation proposals.

Use this workflow to review multilingual labels for bounded display clusters and provide safe truncation proposals.

## Operational decisions

1. Read a UTF-8 label without normalizing or changing the source.
2. Retain combining marks, variation selectors and joined emoji within display clusters.
3. Map cluster positions to source character spans and byte sizes.
4. Produce a 12-cluster UI preview and flag a leading joiner for manual review.

## Inputs and delivery

The main native input is `inputs/label.txt`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/display-clusters.csv`, `deliverables/label-preview.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Not full UAX #29: regional-indicator pairs and all script-specific grapheme rules are not implemented. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
