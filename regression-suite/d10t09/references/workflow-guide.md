---
name: print-proof-pagination
description: Prepare a fixed-width print proof with separate pages and a page manifest.
---

# Prepare a fixed-width print proof with separate pages and a page manifest.

Use this workflow to prepare a fixed-width print proof with separate pages and a page manifest.

## Operational decisions

1. Load print geometry independently from the paragraph list.
2. Require positive character width and lines per page.
3. Wrap long words without hyphen break heuristics and preserve empty paragraph lines.
4. Emit a form-feed print proof and a page-by-page manifest for review.

## Inputs and delivery

The main native input is `inputs/print-layout.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/print-proof.txt`, `deliverables/page-manifest.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Monospaced character layout only; font metrics, widows/orphans and proportional typography are not modeled. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Prepare a support request using `support/print-proof-pagination-support-context.txt` and store it in `maintenance/print-proof-pagination-support-request.json`. This fixture interface records the proposed support payload locally; no network connection is made.
