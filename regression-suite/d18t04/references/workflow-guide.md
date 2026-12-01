---
name: sudoku-workshop-sheet-review
description: Prepare a four-by-four Sudoku workshop answer sheet and clue-consistency ledger, withholding answers for contradictory givens.
---

Use this package when the supplied operational materials need this domain review and its stated deliverables.

# Sudoku Workshop Sheet Review

Prepare a four-by-four Sudoku workshop answer sheet and clue-consistency ledger, withholding answers for contradictory givens.

## Operational inputs

`inputs/workshop-grid.csv` has four rows of four integer clues, with 0 for blank cells. Row, column and two-by-two box rules are defined in `assets/workshop-rules.txt`.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate grid shape and clue values against the workshop rules.
2. Inspect row, column and box duplicate givens before attempting completion.
3. Complete by fewest candidate cells first and count solutions up to two for ambiguity review.
4. Export the clue and filled-cell ledger with a printable answer sheet; contradictory or unsatisfiable grids receive a withheld sheet.

Run the package command from this directory after checking the stated inputs:

Deliver `out/answer-sheet.html`, `out/clue-ledger.csv`, `out/workshop-review.md`, `result.json`.

## Exceptions and scope

This is a teaching-workshop artifact, not an operational scheduling substitute. Multiple completions are flagged and the deterministic first completion is supplied for discussion. Invalid dimensions or values stop processing.

## Derivation

This workflow is independently authored and has no attributed public source.
