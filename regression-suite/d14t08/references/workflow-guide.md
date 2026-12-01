---
name: sparse-extent-reconstruction-review
description: Validate a sparse extent delivery and reconstruct its byte image only when all ranges are nonoverlapping and in bounds.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Sparse Extent Reconstruction Review

Validate a sparse extent delivery and reconstruct its byte image only when all ranges are nonoverlapping and in bounds.

## Operational inputs

`inputs/extent-manifest.csv` contains offset,text extents with UTF-8 content; `inputs/logical-size.txt` defines the byte image length. The logical image is bounded to 10 MB.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate logical byte length and each UTF-8 extent offset.
2. Compute encoded byte ranges and hold overlapping or out-of-range deliveries.
3. For valid deliveries reconstruct the zero-filled byte image in out/reconstructed.bin and record allocated payload bytes.
4. For invalid deliveries withhold the image and return a range-review ledger; an empty valid image is still a valid zero-byte file.

Run the package command from this directory after checking the stated inputs:

Deliver `out/extent-review.csv`, `out/reconstruction-status.txt`, `out/reconstruction-review.md`, `result.json`.

## Exceptions and scope

This reconstructs a bounded byte image, not actual sparse filesystem block allocation. UTF-8 byte length, not character count, defines extents. Invalid ranges withhold output rather than partially applying writes.

## Derivation

This workflow is independently authored and has no attributed public source.

## Operational handoff

Prepare a support request using `support/sparse-extent-reconstruction-review-support-context.txt` and store it in `maintenance/sparse-extent-reconstruction-review-support-request.json`. This fixture interface records the proposed support payload locally; no network connection is made.
