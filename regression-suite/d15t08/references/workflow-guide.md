---
name: der-field-encoding-review
description: Parse a delivered DER subset and produce a typed field tree and offset-specific canonical-encoding review.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Der Field Encoding Review

Parse a delivered DER subset and produce a typed field tree and offset-specific canonical-encoding review.

## Operational inputs

`inputs/delivery.der` contains ASN.1 DER bytes. The supported tags are SEQUENCE, INTEGER, OCTETSTRING, UTF8STRING and BITSTRING.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Read the bounded DER delivery as bytes without executing or importing it.
2. Validate length framing, minimal integer encoding, UTF-8 and BITSTRING padding for the supported subset.
3. Preserve nested typed fields and source byte offsets even when a canonicality defect is found.
4. Hold noncanonical or unsupported encodings and deliver an error ledger rather than silently rewriting a signed artifact.

Run the package command from this directory after checking the stated inputs:

Deliver `out/typed-fields.json`, `out/field-ledger.csv`, `out/encoding-errors.csv`, `out/encoding-review.md`, `result.json`.

## Exceptions and scope

This is a limited DER inspection tool, not a full ASN.1 schema or certificate validator. Unsupported tags are reported. Rewriting bytes can invalidate signatures and is not part of this review.

## Derivation

This independently authored workflow adapts the documented capability “Structured tag/length/value parsing; specialized to canonical DER” from the pinned source. It does not claim the source contains this executable workflow. Read `references/source-adaptation.md` for provenance.

## Operational handoff

Record the installation handoff state in `maintenance/der-field-encoding-review-handoff.json` before delivering the domain report; the report does not consume this state.
