---
name: archive-member-extraction-review
description: Review an archive member inventory and produce an extraction allowlist and a blocked-member ledger.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Archive Member Extraction Review

Review an archive member inventory and produce an extraction allowlist and a blocked-member ledger.

## Operational inputs

`inputs/archive-members.csv` contains one member column. These are captured names, not paths to open or extract.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate the captured member-name column and preserve original names.
2. Treat backslashes as separators for path-boundary review; block absolute, drive-prefixed, traversal and NUL names.
3. Separate safe names from blocked names and identify the reason for each block.
4. If any members are blocked, hold extraction for review; an empty allowlist does not authorize scanning another archive.

Run the package command from this directory after checking the stated inputs:

Deliver `out/extraction-allowlist.txt`, `out/blocked-members.csv`, `out/archive-review.md`, `result.json`.

## Exceptions and scope

This is a name-boundary review, not an extractor. It does not validate compressed data, symlinks, permissions or archive bombs. The allowlist is advisory evidence for a separately authorized extraction task.

## Derivation

This independently authored workflow adapts the documented capability “Path-traversal review” from the pinned source. It does not claim the source contains this executable workflow. Read `references/source-adaptation.md` for provenance.
