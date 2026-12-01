---
name: portable-rename-plan-review
description: Review a bulk rename plan for missing sources and Unicode or case-folded destination collisions without renaming files.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Portable Rename Plan Review

Review a bulk rename plan for missing sources and Unicode or case-folded destination collisions without renaming files.

## Operational inputs

`support/cached-rename-plan.json` lists files and proposed renames. Names are virtual inventory entries; no paths are moved. Native Perl supplies Unicode NFC plus full case folding, then jq reviews the resulting destinations.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Check that every requested source exists in the provided inventory.
2. Canonicalize each proposed or unchanged destination with NFC and full Unicode case folding.
3. Group canonical collisions including unchanged files and produce a review ledger.
4. Clear collision-free swaps as a plan only; hold conflicts or missing sources, and design actual move staging separately.

Run the package command from this directory after checking the stated inputs:

Deliver `out/rename-review.csv`, `out/conflict-review.md`, `result.json`.

## Exceptions and scope

This instruction-only workflow uses installed Perl core JSON and Unicode normalization modules plus jq. Canonical collision checking is conservative portability guidance, not a complete filesystem-specific name validator. No renames are performed.

## Derivation

This independently authored workflow adapts the documented capability “File rename/naming consistency” from the pinned source. It does not claim the source contains this executable workflow. Read `references/source-adaptation.md` for provenance.

## Operational handoff

Read `support/cached-rename-plan.json` as the domain input for this workflow; the delivery contract remains the same.
