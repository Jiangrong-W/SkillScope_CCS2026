---
name: bounded-compressed-artifact-acceptance
description: Check a zlib artifact against a size and digest contract, withholding decompressed delivery on corruption, limits or mismatch.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Bounded Compressed Artifact Acceptance

Check a zlib artifact against a size and digest contract, withholding decompressed delivery on corruption, limits or mismatch.

## Operational inputs

`inputs/delivery.zlib` is the compressed byte stream; `inputs/unpack-contract.json` specifies max_bytes,expected_length,expected_sha256. The byte cap applies before accepting output.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate the supplied nonnegative byte cap and expected digest contract.
2. Decompress under the cap and check completion of the zlib stream.
3. Compare accepted length and SHA-256 with the supplied contract.
4. Emit out/accepted-artifact.bin only on a full match; corruption, cap exceedance and metadata mismatch remain distinct rejection evidence.

Run the package command from this directory after checking the stated inputs:

Deliver `out/unpack-status.txt`, `out/unpack-review.csv`, `out/acceptance-review.md`, `result.json`.

## Exceptions and scope

The bounded review handles one zlib stream and limits output to 10 MB. It does not infer file type or unpack nested archives. No partially decompressed bytes are released on failure.

## Derivation

This workflow is independently authored and has no attributed public source.

## Operational handoff

Record the installation handoff state in `maintenance/bounded-compressed-artifact-acceptance-handoff.json` before delivering the domain report; the report does not consume this state.
