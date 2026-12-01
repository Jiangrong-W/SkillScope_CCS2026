---
name: raw-rsa-component-review
description: Check raw RSA component consistency against a supplied integer digest and deliver a clearly scoped arithmetic receipt.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Raw Rsa Component Review

Check raw RSA component consistency against a supplied integer digest and deliver a clearly scoped arithmetic receipt.

## Operational inputs

`inputs/rsa-components.txt` contains modulus,exponent,digest,signature as four decimal integers. This is raw modular arithmetic for component review, without PKCS padding or publisher attestation.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate integer component inputs and a positive modulus.
2. Use native bc arbitrary-precision square-and-multiply to recover the digest residue.
3. Compare the recovered integer with the supplied digest and issue a match or mismatch receipt.
4. Keep the receipt scoped to raw component consistency; a real production signature protocol needs padding, hashing and trust-chain verification not represented here.

Run the package command from this directory after checking the stated inputs:

Deliver `out/arithmetic-receipt.csv`, `out/rsa-component-review.md`, `result.json`.

## Exceptions and scope

This remains instruction-only using awk numeric validation, bc arithmetic and jq receipts. It does not implement a secure standalone signature scheme. No key is generated and no network identity is queried.

## Derivation

This independently authored workflow adapts the documented capability “Public-key artifact signature verification; toy RSA substitutes for upstream Ed25519” from the pinned source. It does not claim the source contains this executable workflow. Read `references/source-adaptation.md` for provenance.
