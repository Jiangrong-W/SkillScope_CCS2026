---
name: plain-text-accessibility-copy
description: Prepare an accessible plain-text copy of bounded Markdown while retaining fenced code content.
---

# Prepare an accessible plain-text copy of bounded Markdown while retaining fenced code content.

Use this workflow to prepare an accessible plain-text copy of bounded Markdown while retaining fenced code content.

## Operational decisions

1. Read native Markdown and keep original line endings where retained.
2. Strip heading/emphasis/link/code wrappers only outside fenced code.
3. Preserve fenced code content, including underscores and a final non-newline fragment.
4. Deliver plain text and an accessibility/read-time review; flag an unclosed fence.

## Inputs and delivery

The main native input is `inputs/publication.md`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/publication.txt`, `deliverables/accessibility-review.json`, `deliverables/workflow-data.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Bounded Markdown conversion only; images contribute their labels, and complex tables/HTML/reference links are not rendered. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
