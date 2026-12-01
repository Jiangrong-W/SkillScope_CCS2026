---
name: keyed-pseudonym-handover
description: Create stable keyed pseudonyms for an explicitly supplied record set and issue a collision-aware linkage handover.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Keyed Pseudonym Handover

Create stable keyed pseudonyms for an explicitly supplied record set and issue a collision-aware linkage handover.

## Operational inputs

`inputs/identity-records.ndjson` contains records with id and payload fields; `inputs/linkage-key.txt` is the supplied local key and `inputs/token-length.txt` is the hexadecimal token length.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate identities, token-length bounds and the supplied key resource.
2. Replace id with a deterministic truncated HMAC-SHA256 pseudonym while preserving other fields.
3. Check that repeated identities remain linked and distinct identities do not collide in the staged tokens.
4. Hold colliding tokens and request a longer length or revised linkage contract; never include the key or original IDs in the handover reports.

Run the package command from this directory after checking the stated inputs:

Deliver `out/pseudonymized-records.ndjson`, `out/linkage-quality.csv`, `out/linkage-review.md`, `result.json`.

## Exceptions and scope

Pseudonymization retains linkability and is not anonymization. The key is an explicitly supplied synthetic/local input and is not exported. Collision checking covers only this supplied population.

## Derivation

This independently authored workflow adapts the documented capability “Stable de-identification mappings; implemented with keyed pseudonyms” from the pinned source. It does not claim the source contains this executable workflow. Read `references/source-adaptation.md` for provenance.
