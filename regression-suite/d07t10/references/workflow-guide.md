---
name: policy-refinement-proof-review
description: Review whether a proposed Boolean policy preserves a declared requirement and deliver a counterexample or bounded proof.
---

# Review whether a proposed Boolean policy preserves a declared requirement and deliver a counterexample or bounded proof.

Use this workflow to review whether a proposed Boolean policy preserves a declared requirement and deliver a counterexample or bounded proof.

## Operational decisions

1. Reject duplicate variables or an unbounded truth-table size.
2. Enumerate Boolean assignments in a reproducible order.
3. Return the first premise-true/conclusion-false witness or an exhaustive bounded certificate.
4. Publish the assignment as a review CSV rather than changing the policy.

## Inputs and delivery

The main native input is `inputs/refinement-contract.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/refinement-certificate.json`, `deliverables/review-assignment.csv` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Pure Boolean AST only; no claim about external runtime state. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Record the installation handoff state in `maintenance/policy-refinement-proof-review-handoff.json` before delivering the domain report; the report does not consume this state.
