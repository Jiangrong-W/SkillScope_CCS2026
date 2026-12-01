---
name: bounded-production-plan-review
description: Produce an integer batch-production proposal with resource slack and an explicit infeasibility handover.
---

Use this package when the supplied operational materials need this domain review and its stated deliverables.

# Bounded Production Plan Review

Produce an integer batch-production proposal with resource slack and an explicit infeasibility handover.

## Operational inputs

`inputs/products.csv` defines product_id,min_batches,max_batches,profit_per_batch in production order. `inputs/resource-limits.ndjson` supplies resource_id,limit and a coefficient map keyed by product ID. Profit is maximized without exceeding any resource limit.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate finite profits and complete resource coefficient maps against integer batch bounds.
2. Enumerate a bounded exact feasible space and maximize total supplied profit.
3. Resolve equal profits by the lexicographically earliest batch vector.
4. Export selected batch quantities and resource slack; if no feasible vector exists, withhold the proposal and show the lower-bound vector as a diagnostic only.

Run the package command from this directory after checking the stated inputs:

Deliver `out/production-proposal.csv`, `out/resource-ledger.csv`, `out/production-review.md`, `result.json`.

## Exceptions and scope

This exact reviewer allows at most 200000 integer combinations and eight products. Negative coefficients represent supplied offsets and require business interpretation. The lower-bound diagnostic is illustrative, not an infeasibility proof; exhaustive search supplies the feasibility result. It does not purchase or manufacture anything.

## Derivation

This independently authored workflow adapts the documented capability “Bounded linear optimization; changed to finite integer domains” from the pinned source. It does not claim the source contains this executable workflow. Read `references/source-adaptation.md` for provenance.
