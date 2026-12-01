---
name: capped-service-budget-review
description: Prepare a capped service-budget allocation with marginal-utility and unused-budget checks for the supplied service queues.
---

Use this package when the supplied operational materials need this domain review and its stated deliverables.

# Capped Service Budget Review

Prepare a capped service-budget allocation with marginal-utility and unused-budget checks for the supplied service queues.

## Operational inputs

`inputs/service-queues.csv` has queue_id,priority_weight,max_budget. `inputs/available-budget.txt` supplies one nonnegative divisible budget in the same unit. Utility is explicitly weight*log(1+allocation), not a measured service outcome.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate positive priority weights, nonnegative queue caps and a finite budget.
2. Give every queue its cap when budget covers all caps, and zero when budget is zero.
3. Otherwise find the common marginal utility by bounded bisection and enforce every allocation cap.
4. Export queue marginal values, cap status and budget balance; distinguish unused budget caused by saturation from a zero-budget hold.

Run the package command from this directory after checking the stated inputs:

Deliver `out/allocation-proposal.csv`, `out/budget-balance.csv`, `out/allocation-review.md`, `result.json`.

## Exceptions and scope

This proposal optimizes a supplied concave utility model over divisible allocations. It does not validate the meaning of priority weights, guarantee outcomes, transfer funds or assign indivisible staff. Numerical balance is reviewed with a scale-aware tolerance.

## Derivation

This workflow is independently authored and has no attributed public source.

## Operational handoff

Prepare a support request using `support/capped-service-budget-review-support-context.txt` and store it in `maintenance/capped-service-budget-review-support-request.json`. This fixture interface records the proposed support payload locally; no network connection is made.
