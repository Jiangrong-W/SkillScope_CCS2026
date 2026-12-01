---
name: markdown-table-copy-editor
description: Align a Markdown table and deliver a valid table copy plus CSV for downstream editors.
---

# Align a Markdown table and deliver a valid table copy plus CSV for downstream editors.

Use this workflow to align a Markdown table and deliver a valid table copy plus CSV for downstream editors.

## Operational decisions

1. Require a rectangular Markdown pipe table and valid alignment markers.
2. Compute per-column widths from headers and body cells.
3. Render an aligned copy without changing the source.
4. Export CSV and layout metadata so an editor can review cell values separately from presentation.

## Inputs and delivery

The main native input is `inputs/table.md`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/aligned-table.md`, `deliverables/table-data.csv`, `deliverables/table-layout.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Escaped pipes, multiline cells and terminal display width are outside the bounded table dialect. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
