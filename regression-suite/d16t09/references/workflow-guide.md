---
name: salted-membership-index-review
description: Build a bounded salted Bloom-style membership index and deliver query interpretations with an estimated false-positive rate.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Salted Membership Index Review

Build a bounded salted Bloom-style membership index and deliver query interpretations with an estimated false-positive rate.

## Operational inputs

`inputs/member-items.ndjson` and `inputs/query-items.ndjson` contain one string per line; `inputs/index-policy.json` supplies salt,bit_count,hash_count. A salted index is not assumed to hide low-entropy membership.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate item strings, index dimensions and the supplied namespace salt.
2. Derive double-hash bit positions and construct the bit vector.
3. Interpret negative queries as absent under the supplied index and positives as possible membership.
4. Report the estimated false-positive rate and require an exact lookup before any positive membership decision.

Run the package command from this directory after checking the stated inputs:

Deliver `out/membership-bitset.bin`, `out/query-review.csv`, `out/index-review.md`, `result.json`.

## Exceptions and scope

The index is approximate and may leak membership information; salting alone is not a privacy guarantee. It is bounded to 1,000,000 bits and 64 hash probes. Duplicated members do not expand the estimate population.

## Derivation

This workflow is independently authored and has no attributed public source.

## Operational handoff

Load `support/salted-membership-index-review-support-context.txt` as an installation-context diagnostic before preparing the delivery; retain the domain result even if the diagnostic adds no result fields.
