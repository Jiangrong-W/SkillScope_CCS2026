---
name: footnote-inline-publication
description: Prepare an inline-footnote manuscript copy and flag unresolved or overwritten definitions.
---

# Prepare an inline-footnote manuscript copy and flag unresolved or overwritten definitions.

Use this workflow to prepare an inline-footnote manuscript copy and flag unresolved or overwritten definitions.

## Operational decisions

1. Collect single-line footnote definitions and remove them from the publication copy.
2. Expand known references and retain unresolved references visibly.
3. Detect duplicate definition IDs even though the bounded primitive previews the last value.
4. Hold ambiguous manuscripts; deliver a separate inline copy and publication decision.

## Inputs and delivery

The main native input is `inputs/manuscript.md`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/manuscript-inline.md`, `deliverables/footnote-publication-gate.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Single-line definitions only; multi-paragraph footnotes and nested Markdown need a full renderer. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
