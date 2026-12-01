---
name: reusable-artifact-block-plan
description: Prepare a byte-accurate copy-and-literal delta plan between two UTF-8 artifacts and document reusable blocks.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Reusable Artifact Block Plan

Prepare a byte-accurate copy-and-literal delta plan between two UTF-8 artifacts and document reusable blocks.

## Operational inputs

`inputs/old-artifact.txt` and `inputs/new-artifact.txt` are exact UTF-8 byte sequences; `inputs/block-size.txt` is a positive fixed byte block size. The native tool workflow preserves byte offsets, including multibyte text.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Read artifact bytes with native od and preserve UTF-8 decoding boundaries.
2. Index old fixed-size blocks only when each complete block is independently valid UTF-8.
3. Scan new byte windows for exact reusable blocks, emitting intervening literal text.
4. Deliver an ordered patch plan and reuse count; do not modify either source and do not split invalid UTF-8 literals.

Run the package command from this directory after checking the stated inputs:

Deliver `out/delta-operations.csv`, `out/reuse-review.md`, `result.json`.

## Exceptions and scope

This instruction-only native jq planner uses exact byte comparison rather than a weak-checksum prefilter. It preserves the copy/literal contract and byte offsets. It plans only; no delta is applied to a production artifact.

## Derivation

This workflow is independently authored and has no attributed public source.

## Operational handoff

Write the installation handoff state to `maintenance/reusable-artifact-block-plan-handoff.json` before delivering the domain report; the report does not consume this state.
