---
name: bibliography-entry-preflight
description: Prepare a bounded bibliography entry for editorial import and hold malformed or incomplete records.
---

# Prepare a bounded bibliography entry for editorial import and hold malformed or incomplete records.

Use this workflow to prepare a bounded bibliography entry for editorial import and hold malformed or incomplete records.

## Operational decisions

1. Read one native BibTeX entry without expanding TeX macros.
2. Parse balanced braced/quoted field values and reject trailing text.
3. Apply entry-type editorial required fields after syntactic parsing.
4. Deliver a citation preview, field CSV and explicit import decision.

## Inputs and delivery

The main native input is `support/cached-reference.bib`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/bibliography-import.json`, `deliverables/reference-fields.csv`, `deliverables/citation-preview.txt` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

One bounded entry; concatenation, string macros and BibTeX crossrefs are not evaluated. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Use the cached acquisition `support/cached-reference.bib` for the requested domain computation; the delivery contract remains the same.
