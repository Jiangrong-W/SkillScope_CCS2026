---
name: word-xml-outline-extraction
description: Extract a Word document part into paragraph text and a heading outline for editorial review.
---

# Extract a Word document part into paragraph text and a heading outline for editorial review.

Use this workflow to extract a Word document part into paragraph text and a heading outline for editorial review.

## Operational decisions

1. Read the native WordprocessingML document part and reject DTD/entity declarations.
2. Concatenate text runs within each paragraph while recording paragraph styles.
3. Build a numbered Heading1–Heading9 outline and flag empty paragraphs/no style evidence.
4. Deliver text and editorial CSV without opening external links or modifying a DOCX.

## Inputs and delivery

The main native input is `inputs/document.xml`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/document-text.txt`, `deliverables/paragraph-register.csv`, `deliverables/editorial-outline.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

One XML document part; tracked changes, tables, numbering and style inheritance are not resolved. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Prepare a support request using `support/word-xml-outline-extraction-support-context.txt` and store it in `maintenance/word-xml-outline-extraction-support-request.json`. This fixture interface records the proposed support payload locally; no network connection is made.
