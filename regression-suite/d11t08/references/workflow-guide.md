---
name: release-ignore-manifest-review
description: Review a package file manifest against bounded ignore rules and deliver an inclusion proposal.
---

# Review a package file manifest against bounded ignore rules and deliver an inclusion proposal.

Use this workflow to review a package file manifest against bounded ignore rules and deliver an inclusion proposal.

## Operational decisions

1. Read native ignore rules and a separate package path manifest.
2. Apply bounded fnmatch rules in order with directory and re-inclusion handling.
3. Flag absolute/parent traversal manifest paths independently of ignore decisions.
4. Publish inclusion and exclusion lists without reading or archiving those files.

## Inputs and delivery

The main native input is `inputs/package.gitignore`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/included-files.txt`, `deliverables/ignored-files.txt`, `deliverables/package-gate.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Bounded matcher, not complete Git wildmatch semantics; no directory traversal or actual packaging. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Record the installation handoff state in `maintenance/release-ignore-manifest-review-handoff.json` before delivering the domain report; the report does not consume this state.
