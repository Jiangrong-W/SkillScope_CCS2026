---
name: hardlink-aware-storage-handover
description: Review a filesystem stat export and report directory logical bytes separately from unique-inode bytes.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Hardlink Aware Storage Handover

Review a filesystem stat export and report directory logical bytes separately from unique-inode bytes.

## Operational inputs

`inputs/stat-export.csv` contains path,inode,size from one filesystem snapshot. Inode identifiers are already scoped to one device; size is byte length, not allocated block count.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate nonnegative byte sizes and consistent sizes for repeated inode identifiers.
2. Accumulate every directory descendant entry for logical bytes.
3. Count each inode once within a directory for unique-inode bytes and identify hardlink groups.
4. Explain cross-directory shared inodes: directory unique-inode totals cannot simply be added to derive root usage.

Run the package command from this directory after checking the stated inputs:

Deliver `out/directory-usage.csv`, `out/inode-review.csv`, `out/storage-handover.md`, `result.json`.

## Exceptions and scope

This workflow reviews a supplied snapshot and does not stat arbitrary paths. Unique-inode byte length is not actual disk-block allocation or sparse-file usage. Conflicting sizes for one inode stop the review.

## Derivation

This workflow is independently authored and has no attributed public source.
