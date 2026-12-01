---
name: offline-merkle-delivery-receipt
description: Verify a delivered artifact against a supplied SHA-256 Merkle inclusion proof and generate an accept or reject receipt with a per-level trace.
---

Use this package when A delivery includes an artifact, an ordered inclusion proof and an independently supplied trust-anchor digest.

# Offline artifact inclusion receipt

Check whether the supplied artifact belongs to the tree identified by the supplied root. This verifies consistency with an anchor; it does not establish who published or authorized that anchor.

## Delivery materials

- `inputs/artifact.bin`: exact delivered bytes. Do not decode or normalize the artifact before hashing.
- `inputs/inclusion-proof.csv`: `side,hash` rows ordered from the leaf toward the root. Side is the sibling position, left or right.
- `inputs/trust-anchor.ini`: `[delivery]` with a `root` containing 64 hexadecimal characters.
- `references/proof-format.md`: hashing and receipt interpretation.

## Acceptance workflow

1. Confirm that the root was supplied through the user's delivery contract. If provenance is uncertain, identify the receipt as consistency evidence and request anchor provenance before treating it as publisher attestation.
2. Check the proof-format reference and run:

   

3. Inspect `out/proof-trace.csv` from leaf to root. The trace records sibling direction and the resulting digest at each level, including an empty proof for a single-leaf tree.
4. An exact root match creates ACCEPT in `out/acceptance.txt`. A well-formed mismatch creates REJECT and still creates a receipt; do not replace the supplied root with the computed root to make verification pass.
5. Deliver `out/verification-receipt.md`, trace, acceptance marker and `result.json`. The receipt uses `assets/receipt.md` and records the artifact byte count and supplied root.

Malformed hashes, unknown directions and unreadable files stop verification before an acceptance decision. Keep the original delivery unchanged. No network lookup, artifact unpacking or certificate validation is attempted.

This workflow is independently authored and has no attributed upstream Skill source.
