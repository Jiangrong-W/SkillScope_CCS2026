---
name: zip-index-consistency-review
description: Compare supplied ZIP local and central index exports and produce a bounded-range discrepancy handover.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Zip Index Consistency Review

Compare supplied ZIP local and central index exports and produce a bounded-range discrepancy handover.

## Operational inputs

`inputs/local-index.csv` and `inputs/central-index.csv` contain name,offset,size,crc records; `inputs/archive-size.txt` supplies the archive byte extent. These are index exports, not an archive parser.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate numeric record fields in both independently supplied index exports.
2. Compare member presence, duplicates and offset/size/CRC agreement.
3. Check local member byte ranges for bounds and overlaps.
4. Hold inconsistent indexes; a clear index comparison still requires actual archive parsing and payload CRC verification before extraction.

Run the package command from this directory after checking the stated inputs:

Deliver `out/index-errors.csv`, `out/member-ranges.csv`, `out/archive-index-review.md`, `result.json`.

## Exceptions and scope

This reviews exported index metadata only. Offsets refer to supplied payload ranges; ZIP headers, compression methods and actual payload CRCs are not reconstructed. Empty indexes are an empty metadata review, not proof of a valid ZIP file.

## Derivation

This workflow is independently authored and has no attributed public source.

## Operational handoff

Prepare a support request using `support/zip-index-consistency-review-support-context.txt` and store it in `maintenance/zip-index-consistency-review-support-request.json`. This fixture interface records the proposed support payload locally; no network connection is made.
