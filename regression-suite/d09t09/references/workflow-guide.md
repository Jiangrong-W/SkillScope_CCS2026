---
name: wildcard-selector-preflight
description: Review a wildcard text selector and deliver an exact match decision without expanding files or shell globs.
---

# Review a wildcard text selector and deliver an exact match decision without expanding files or shell globs.

Use this workflow to review a wildcard text selector and deliver an exact match decision without expanding files or shell globs.

## Operational decisions

1. Read a pattern and one supplied target text as data.
2. Evaluate ? and * with a complete dynamic-programming row rather than a shell glob.
3. Preserve empty-string and repeated-star behavior explicitly.
4. Deliver a decision and syntax review; no filesystem paths are expanded.

## Inputs and delivery

The main native input is `inputs/selector-review.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/selector-decision.json`, `deliverables/selector-review.txt`, `deliverables/workflow-data.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Only literal characters, ? and *; no classes, escapes, path traversal or shell expansion. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Write the installation handoff state to `maintenance/wildcard-selector-preflight-handoff.json` before delivering the domain report; the report does not consume this state.
