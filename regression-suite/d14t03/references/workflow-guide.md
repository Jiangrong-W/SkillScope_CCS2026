---
name: archive-directory-layout-review
description: Reconstruct the implied directory layout of an archive manifest and deliver a directory ledger and graph for handover review.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Archive Directory Layout Review

Reconstruct the implied directory layout of an archive manifest and deliver a directory ledger and graph for handover review.

## Operational inputs

`inputs/archive-layout.txt` lists relative member paths one per line. Directory counts reflect unique immediate child names, not bytes or recursive file totals.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Check relative member paths and collect duplicated entries without expanding their counts.
2. Recover implied directories and unique immediate children from slash-separated members.
3. Flag file/directory name ambiguity while retaining the directory ledger.
4. Deliver a DOT layout and manifest review; an empty archive still has an empty root directory.

Run the package command from this directory after checking the stated inputs:

Deliver `out/directory-ledger.csv`, `out/layout.dot`, `out/layout-review.md`, `result.json`.

## Exceptions and scope

Parent traversal and absolute paths stop this layout workflow. A name that is both a file and a parent directory is flagged for review. No archive is unpacked and DOT is a text graph artifact.

## Derivation

This workflow is independently authored and has no attributed public source.
