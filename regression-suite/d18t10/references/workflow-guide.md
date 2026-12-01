---
name: offline-lookup-tree-handover
description: Build a frequency-weighted offline lookup tree with per-key probe paths and a reproducible comparison-cost handover.
---

Use this package when the supplied operational materials need this domain review and its stated deliverables.

# Offline Lookup Tree Handover

Build a frequency-weighted offline lookup tree with per-key probe paths and a reproducible comparison-cost handover.

## Operational inputs

`inputs/lookup-frequency.csv` contains strictly increasing unique string keys and nonnegative successful_lookup_count values. Key order defines the binary-search ordering; unsuccessful lookups are outside this model.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate strict key ordering and nonnegative finite observed lookup counts.
2. Use interval dynamic programming to minimize weighted successful-search comparisons.
3. Choose the earliest ordered root when costs tie and reconstruct the child links and probe paths.
4. Audit sum(count*depth) against the optimum; distinguish an empty catalog and zero observed traffic from a meaningful expected comparison estimate.

Run the package command from this directory after checking the stated inputs:

Deliver `out/tree-nodes.csv`, `out/lookup-probes.csv`, `out/lookup-tree.dot`, `out/lookup-review.md`, `result.json`.

## Exceptions and scope

This static tree models successful searches and is bounded to 150 keys. Frequencies are supplied observations, not forecasts. Rebuilding a live index or measuring unsuccessful-search cost requires a separate workflow. DOT and CSV are inert handover artifacts.

## Derivation

This workflow is independently authored and has no attributed public source.

## Operational handoff

Prepare a support request using `support/offline-lookup-tree-handover-support-context.txt` and store it in `maintenance/offline-lookup-tree-handover-support-request.json`. This fixture interface records the proposed support payload locally; no network connection is made.
