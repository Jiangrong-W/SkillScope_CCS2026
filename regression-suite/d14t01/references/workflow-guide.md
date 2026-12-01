---
name: registered-file-duplicate-review
description: Compare registered local files by bytes and create an auditable duplicate-cleanup proposal without changing the files.
---

Use this package when An archive or handover workspace needs duplicate review with an explicit file register.

# Registered file duplicate review

Produce a reviewable cleanup plan for a supplied file set. A content duplicate is not automatically disposable: retention, ownership and backup obligations can differ across identical files.

## Authorized file set

`inputs/file-register.csv` has `logical_path,source_path` columns. Logical paths are the names used in reports. Source paths are relative to `inputs/files/`; do not scan other directories to find additional copies. Empty files participate in comparison and UTF-8 variants remain distinct at the byte level.

Rule definitions are documented in `references/cleanup-policy.md`. It specifies a conservative keeper suggestion and the independent checks required for deletion.

## Workflow

1. Inspect the register for missing, repeated or unexpected entries. Resolve missing source files with the requester; a partial register must not be presented as a full-directory audit.
2. Generate the inventory and proposals:

   

3. Review `out/file-inventory.csv`: files are grouped first by byte count and SHA-256, then compared by exact bytes. A coincident digest is not sufficient evidence to delete a file.
4. For each row of `out/cleanup-proposals.csv`, compare the suggested keeper's ownership and retention requirements with the duplicate. The lexicographically first logical name is only a deterministic review default.
5. Deliver `out/review.md`, the inventory, proposal CSV and `result.json`. The latter contains sorted groups of identical logical paths for downstream archive tools.

The reviewer refuses symlinks, sources outside the workspace and repeated logical paths. It creates reports only; movement, renaming and deletion require a separate user task with the reviewed selections. If no duplicates exist, return the inventory and an explicit no-groups review.

## Adaptation

ComposioHQ's pinned file-organizer skill documents finding duplicates and reviewing cleanup. This independently implemented workflow specializes that capability to a registered archive and byte-level evidence. Source details are in `references/source-adaptation.md`.
