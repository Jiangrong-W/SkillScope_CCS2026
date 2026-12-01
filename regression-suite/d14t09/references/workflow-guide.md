---
name: sorted-shard-merge-handover
description: Merge supplied sorted numeric shard files into one ordered stream with a row-level provenance ledger.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Sorted Shard Merge Handover

Merge supplied sorted numeric shard files into one ordered stream with a row-level provenance ledger.

## Operational inputs

`inputs/shard-register.csv` lists shard,path; each registered NDJSON file contains one numeric value per line. Shard order is the source tie-break order.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate the register and each shard as a finite nondecreasing numeric stream.
2. Use a heap merge without discarding equal values.
3. Preserve shard and original row indices to explain deterministic ties.
4. For empty input deliver an empty stream with a header ledger; reject unsorted shards rather than silently sorting away provenance.

Run the package command from this directory after checking the stated inputs:

Deliver `out/merged-values.ndjson`, `out/merge-provenance.csv`, `out/merge-review.md`, `result.json`.

## Exceptions and scope

The inputs are bounded local sorted streams, not arbitrary directories. Values must be finite numbers. No files are modified; equal values remain separate observations.

## Derivation

This workflow is independently authored and has no attributed public source.

## Operational handoff

Prepare a support request using `support/sorted-shard-merge-handover-support-context.txt` and store it in `maintenance/sorted-shard-merge-handover-support-request.json`. This fixture interface records the proposed support payload locally; no network connection is made.
