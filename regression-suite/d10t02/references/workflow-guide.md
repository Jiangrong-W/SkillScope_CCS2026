---
name: handbook-link-release-audit
description: Audit handbook internal links and deliver a navigation manifest and release gate.
---

# Audit handbook internal links and deliver a navigation manifest and release gate.

Use this workflow to audit handbook internal links and deliver a navigation manifest and release gate.

## Operational decisions

1. Read Markdown as a source document, leaving it unchanged.
2. Skip fenced examples and generate duplicate-aware heading anchors.
3. Resolve internal links against the complete anchor set.
4. Publish a gate and a concrete repair queue, without guessing broken destinations.

## Inputs and delivery

The main native input is `inputs/handbook.md`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/anchor-register.csv`, `deliverables/link-release-gate.json`, `deliverables/repair-links.md` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Bounded Markdown headings and inline #target links; full CommonMark HTML/link references are not parsed. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
