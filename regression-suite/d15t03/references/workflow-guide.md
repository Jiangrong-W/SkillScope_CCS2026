---
name: hamming-codeword-diagnostic
description: Diagnose a seven-bit Hamming delivery, stage a single-error correction and provide a parity-check ledger.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Hamming Codeword Diagnostic

Diagnose a seven-bit Hamming delivery, stage a single-error correction and provide a parity-check ledger.

## Operational inputs

`inputs/received-codeword.txt` contains exactly seven bits. The review assumes at most one bit error in a Hamming(7,4) codeword.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate the bit length and alphabet before interpreting parity.
2. Compute parity syndrome and identify the assumed single-error position.
3. Stage a corrected codeword and extract data positions 3,5,6,7.
4. Record no detected error when syndrome is zero, while preserving the single-error assumption and inability to diagnose multi-bit corruption.

Run the package command from this directory after checking the stated inputs:

Deliver `out/corrected-codeword.txt`, `out/parity-ledger.csv`, `out/correction-review.md`, `result.json`.

## Exceptions and scope

Hamming(7,4) without an extra overall parity bit does not reliably distinguish multiple-bit errors. This is a diagnostic/staging workflow, not an unconditional correctness guarantee.

## Derivation

This workflow is independently authored and has no attributed public source.
