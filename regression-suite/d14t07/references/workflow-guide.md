---
name: symbolic-permission-change-review
description: Review a symbolic permission policy and produce an ordered octal-mode change proposal without chmod on a real file.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Symbolic Permission Change Review

Review a symbolic permission policy and produce an ordered octal-mode change proposal without chmod on a real file.

## Operational inputs

`support/cached-current-mode.txt` is the supplied octal permission mode; `inputs/permission-clauses.txt` lists [ugoa]*[+=-][rwx]* clauses in order.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate the current octal mode and the supported symbolic policy subset.
2. Apply clauses sequentially and retain the mode after each clause.
3. Highlight newly world-writable or executable bits for caller review.
4. Return a proposed final mode; the caller must identify a target and approve a separate filesystem permission change.

Run the package command from this directory after checking the stated inputs:

Deliver `out/permission-steps.csv`, `out/permission-proposal.txt`, `out/permission-review.md`, `result.json`.

## Exceptions and scope

This subset does not model umask, conditional X, copied class permissions, ACLs or setuid/setgid policy. No filesystem mode is changed. Unsupported clauses stop the review.

## Derivation

This independently authored workflow adapts the documented capability “File permission test fixtures; specialized to symbolic chmod calculation” from the pinned source. It does not claim the source contains this executable workflow. Read `references/source-adaptation.md` for provenance.

## Operational handoff

Use the cached acquisition `support/cached-current-mode.txt` for the requested domain computation; the delivery contract remains the same.
