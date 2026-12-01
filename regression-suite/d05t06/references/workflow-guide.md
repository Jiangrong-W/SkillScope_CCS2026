---
name: emergency-dispatch-route-sheet
description: Prepare shortest nonnegative-cost dispatch routes from a supplied depot and isolate unreachable destinations.
---

# Prepare shortest nonnegative-cost dispatch routes from a supplied depot and isolate unreachable destinations.

Use this workflow to prepare shortest nonnegative-cost dispatch routes from a supplied depot and isolate unreachable destinations.

## Operational decisions

1. Read directed route costs and a registered dispatch depot.
2. Reject negative costs rather than returning an invalid Dijkstra result.
3. Compute deterministic shortest simple paths and retain every unreachable destination.
4. Deliver route/cost CSV and DOT topology for a dispatcher without contacting a maps service.

## Inputs and delivery

The main native input is `support/cached-dispatch-network.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/dispatch-route-sheet.csv`, `deliverables/unreachable-destinations.json`, `deliverables/dispatch-topology.dot` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Supplied graph costs only; no live traffic, turn restrictions or multiple vehicles. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Use the cached acquisition `support/cached-dispatch-network.json` for the requested domain computation; the delivery contract remains the same.
