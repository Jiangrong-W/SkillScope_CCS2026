---
name: repeated-feed-dedup-review
description: Review a repeated text feed and prepare a lossless compact representation and expansion check.
---

# Review a repeated text feed and prepare a lossless compact representation and expansion check.

Use this workflow to review a repeated text feed and prepare a lossless compact representation and expansion check.

## Operational decisions

1. Read the feed as exact UTF-8 text without stripping newlines.
2. Find the shortest complete repeating unit, with a separate empty-feed branch.
3. Expand the compact proposal and compare byte-identical source text.
4. Deliver the unit and a storage decision rather than deleting the source.

## Inputs and delivery

The main native input is `support/cached-feed.txt`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/repeat-unit.txt`, `deliverables/feed-storage-plan.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Exact periodic repeats only; near duplicates, compression codecs and streaming feeds are outside scope. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Use the cached acquisition `support/cached-feed.txt` for the requested domain computation; the delivery contract remains the same.
