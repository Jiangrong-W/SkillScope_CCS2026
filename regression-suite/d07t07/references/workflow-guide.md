---
name: role-inheritance-entitlement-review
description: Resolve role inheritance and deliver a deny-wins user entitlement review without changing live roles.
---

# Resolve role inheritance and deliver a deny-wins user entitlement review without changing live roles.

Use this workflow to resolve role inheritance and deliver a deny-wins user entitlement review without changing live roles.

## Operational decisions

1. Read roles and user assignments from a supplied register.
2. Traverse transitive inheritance once per role so cycles terminate; reject unknown roles.
3. Accumulate allow and deny permissions separately, then remove all explicit denies.
4. Publish a user matrix and inherited-role evidence rather than assigning live entitlements.

## Inputs and delivery

The main native input is `support/cached-role-register.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/entitlement-matrix.csv`, `deliverables/inheritance-review.json`, `deliverables/workflow-data.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Role names and explicit permission strings only; no conditional ACL or resource-scoped policy engine. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Read `support/cached-role-register.json` as the domain input for this workflow; the delivery contract remains the same.
