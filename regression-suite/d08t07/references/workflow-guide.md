---
name: relational-key-design-review
description: Review a proposed relational key and explain dependency closure for schema design.
---

# Review a proposed relational key and explain dependency closure for schema design.

Use this workflow to review a proposed relational key and explain dependency closure for schema design.

## Operational decisions

1. Load declared attributes, dependencies and proposed key.
2. Compute a fixed-point attribute closure and a reproducible derivation trail.
3. Remove each proposed key attribute in isolation to test minimality.
4. Report unreachable attributes or candidate-key advice before a DBA adds constraints.

## Inputs and delivery

The main native input is `support/cached-key-design.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/key-derivation.json`, `deliverables/key-design-advice.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Dependencies are supplied assumptions; this workflow does not infer them from production data. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Use the cached acquisition `support/cached-key-design.json` for the requested domain computation; the delivery contract remains the same.
