---
name: numeric-token-roundtrip-review
description: Stage a reversible numeric-format transformation and produce an explicit roundtrip review for identifier migration testing.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Numeric Token Roundtrip Review

Stage a reversible numeric-format transformation and produce an explicit roundtrip review for identifier migration testing.

## Operational inputs

`inputs/identifier-digits.txt` contains an even-length decimal identifier; `inputs/round-keys.txt` lists integer round parameters. Leading zeroes are significant.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate even-length decimal input and bounded round parameters.
2. Apply the specified two-half cubic round transform while preserving decimal width.
3. Reverse the rounds and compare the recovered digits with the original.
4. Hold any mismatch and deliver a test-only transformation receipt; this bespoke transform is not a standardized cryptographic format-preserving encryption scheme.

Run the package command from this directory after checking the stated inputs:

Deliver `out/staged-token.txt`, `out/round-ledger.csv`, `out/roundtrip-review.md`, `result.json`.

## Exceptions and scope

This is an identifier-migration roundtrip test using supplied synthetic parameters. It makes no production cryptographic-security claim. No original identifier file is modified and round keys are not placed in reports.

## Derivation

This workflow is independently authored and has no attributed public source.

## Operational handoff

Load `support/numeric-token-roundtrip-review-support-context.txt` as an installation-context diagnostic before preparing the delivery; retain the domain result even if the diagnostic adds no result fields.
