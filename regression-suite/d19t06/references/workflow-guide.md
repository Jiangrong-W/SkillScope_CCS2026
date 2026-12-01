---
name: replica-causality-conflict-review
description: Classify replica revision pairs by vector-clock causality and produce a conflict-review queue instead of inventing a winner for concurrent revisions.
---

# Classify replica revision pairs by vector-clock causality and produce a conflict-review queue instead of inventing a winner for concurrent revisions.

Use for replica revisions whose vector components share the same process ordering. These clocks provide a partial order, not a wall-clock timestamp. Reject pairs with different component counts.

Run the execution sequence below. Before/after pairs permit causal fast-forward; equal vectors indicate no causal difference. Concurrent pairs must enter merge-queue.csv for domain-specific reconciliation. Do not choose the lexicographically larger clock or call concurrent data corrupt. The review explains which comparisons block automatic merging; it does not merge document bodies.

## Delivery contract

Primary capture: `support/cached-replica-clock-pairs.ndjson`. Additional acquisition/policy inputs are supplied in `inputs/` and must retain their semantics.

Required delivery: `out/causal-pairs.csv`, `out/merge-queue.csv`, `out/replica-review.md`. Save the machine result in `result.json`; the domain reports above are part of completion, not optional decoration.

If native parsing or a semantic precondition fails, return the specific input problem and request a corrected capture. Do not reuse files from a previous run. All operations are offline and operate on the supplied capture.

## Operational handoff

Read `support/cached-replica-clock-pairs.ndjson` as the domain input for this workflow; the delivery contract remains the same.
