---
name: document-section-release-review
description: Review a document section order against an editorial contract and deliver an acceptance checklist.
---

# Review a document section order against an editorial contract and deliver an acceptance checklist.

Use this workflow to review a document section order against an editorial contract and deliver an acceptance checklist.

## Operational decisions

1. Read the observed section list and independently supplied required order.
2. Distinguish missing sections, repeated required sections and ordering errors.
3. Allow extra sections without disturbing the relative required order.
4. Publish an acceptance checklist and explicit repair gate, leaving the manuscript untouched.

## Inputs and delivery

The main native input is `support/cached-section-register.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/section-checklist.csv`, `deliverables/editorial-gate.json`, `deliverables/workflow-data.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Sections are supplied names, not inferred from typography; semantic section content is not judged. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Read `support/cached-section-register.json` as the domain input for this workflow; the delivery contract remains the same.
