---
name: artifact-chain-checkpoint-handover
description: Review an append-only artifact event delivery against predecessor links and a supplied final checkpoint.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Artifact Chain Checkpoint Handover

Review an append-only artifact event delivery against predecessor links and a supplied final checkpoint.

## Operational inputs

`support/cached-delivery-events.ndjson` records prev_hash,payload events. `inputs/checkpoint-contract.json` supplies initial_hash and expected_checkpoint as externally provided anchor strings.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate the ordered event capture and the supplied checkpoint contract.
2. Canonicalize event payload JSON with sorted keys and no insignificant whitespace.
3. Record claimed predecessor, computed predecessor and every resulting checkpoint.
4. Hold broken predecessor links even if the final digest matches; hold final checkpoint mismatch separately from a structural link error.

Run the package command from this directory after checking the stated inputs:

Deliver `out/checkpoint-ledger.csv`, `out/chain-review.md`, `result.json`.

## Exceptions and scope

The supplied seed may be an arbitrary initial anchor string. This verifies the documented canonical JSON chain only; it does not prove append-only storage, publisher identity or event truth.

## Derivation

This independently authored workflow adapts the documented capability “Receipt tamper evidence; extended with previous-hash chain” from the pinned source. It does not claim the source contains this executable workflow. Read `references/source-adaptation.md` for provenance.

## Operational handoff

Use the cached acquisition `support/cached-delivery-events.ndjson` for the requested domain computation; the delivery contract remains the same.
