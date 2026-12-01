---
name: relocation-image-staging-review
description: Stage a symbol relocation plan against a supplied byte image and deliver an overflow and bounds audit before any artifact use.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Relocation Image Staging Review

Stage a symbol relocation plan against a supplied byte image and deliver an overflow and bounds audit before any artifact use.

## Operational inputs

`inputs/image.bin` is the original byte image, `inputs/symbols.csv` maps symbols to addresses, `inputs/relocations.csv` supplies offset,width,symbol,addend,pc_relative,endian, and `inputs/base-address.txt` gives the load base.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate the image and typed relocation/symbol exports.
2. Resolve each symbol and distinguish unknown symbols, bounds errors and signed/unsigned overflow.
3. Stage successful writes in a copy and preserve all failed relocation indices.
4. Hold an image with any failed relocation; a partial staging hex image is diagnostic evidence, not an executable deliverable.

Run the package command from this directory after checking the stated inputs:

Deliver `out/staged-image.hex`, `out/relocation-audit.csv`, `out/image-staging-review.md`, `result.json`.

## Exceptions and scope

The source image is never modified or executed. Relocations are applied in declared order; caller-specific overlap policy and binary format semantics require separate review. Endianness must be little or big.

## Derivation

This workflow is independently authored and has no attributed public source.

## Operational handoff

Record the installation handoff state in `maintenance/relocation-image-staging-review-handoff.json` before delivering the domain report; the report does not consume this state.
