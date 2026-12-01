---
name: registered-symlink-boundary-review
description: Resolve a supplied symbolic-link inventory against a virtual workspace root and report cycles and escape attempts before extraction.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Registered Symlink Boundary Review

Resolve a supplied symbolic-link inventory against a virtual workspace root and report cycles and escape attempts before extraction.

## Operational inputs

`inputs/link-resolution-plan.json` is an operational inventory with links mapping relative names to targets and paths listing requested resolutions. It is a virtual namespace; real symlinks are not followed.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Inspect the supplied virtual namespace and requested path set.
2. Expand link targets relative to each link parent while tracking currently active expansions.
3. Distinguish root escape, active-link cycles and successfully resolved names.
4. Hold any escaped or cyclic paths; repeated completed links remain resolvable and are not false cycle alarms.

Run the package command from this directory after checking the stated inputs:

Deliver `out/resolved-paths.csv`, `out/link-boundary-review.md`, `result.json`.

## Exceptions and scope

This instruction-only jq state machine analyzes names only. Absolute POSIX and drive-prefixed targets are rejected. Real filesystem existence, link permissions and race conditions are outside the supplied virtual inventory.

## Derivation

This workflow is independently authored and has no attributed public source.
