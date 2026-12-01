---
name: conventional-commit-release-editor
description: Create a release changelog and conservative version-bump advice from a commit-message register.
---

# Create a release changelog and conservative version-bump advice from a commit-message register.

Use this workflow to create a release changelog and conservative version-bump advice from a commit-message register.

## Operational decisions

1. Read complete commit-message strings, including breaking-change trailers.
2. Parse conventional subjects and distinguish features, fixes and explicit breaking changes.
3. Choose major/minor/patch/none by precedence and retain unparsed messages for review.
4. Generate a Markdown changelog and maintainer approval advice without tagging or publishing.

## Inputs and delivery

The main native input is `support/cached-commit-register.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/CHANGELOG.md`, `deliverables/release-version-review.json`, `deliverables/workflow-data.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Conventional message syntax only; no ancestry analysis, semantic compatibility proof or package publication. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Read `support/cached-commit-register.json` as the domain input for this workflow; the delivery contract remains the same.
