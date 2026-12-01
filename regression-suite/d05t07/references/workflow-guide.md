---
name: shipment-capacity-allocation-review
description: Prepare a feasible shipment allocation and bottleneck certificate from a directed capacity network.
---

# Prepare a feasible shipment allocation and bottleneck certificate from a directed capacity network.

Use this workflow to prepare a feasible shipment allocation and bottleneck certificate from a directed capacity network.

## Operational decisions

1. Read a directed shipping network and reject invalid terminals or negative capacity.
2. Allocate maximal flow while summing repeated arc capacities and removing opposing circulation.
3. Verify per-arc capacity, terminal totals and every intermediate conservation equation.
4. Deliver a shipment CSV and matching bottleneck cut certificate without booking shipments.

## Inputs and delivery

The main native input is `support/cached-shipping-capacities.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/shipment-allocation.csv`, `deliverables/bottleneck-certificate.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Static divisible flow only; integer vehicle schedules, lower bounds and per-shipment costs are not modeled. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Use the cached acquisition `support/cached-shipping-capacities.json` for the requested domain computation; the delivery contract remains the same.
