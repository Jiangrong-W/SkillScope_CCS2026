---
name: edge-inspection-route-book
description: Prepare a route book that inspects every undirected link exactly once, or hold an infeasible route.
---

# Prepare a route book that inspects every undirected link exactly once, or hold an infeasible route.

Use this workflow to prepare a route book that inspects every undirected link exactly once, or hold an infeasible route.

## Operational decisions

1. Read registered nodes and each undirected inspection edge occurrence.
2. Check odd-degree feasibility and construct a deterministic Euler walk.
3. Validate the proposed walk against the complete edge multiset, including repeated links.
4. Deliver dispatch start/end and a route book, or an explicit held decision.

## Inputs and delivery

The main native input is `inputs/inspection-links.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/inspection-route.csv`, `deliverables/inspection-dispatch.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

No travel times, repeated-edge route optimization or vehicle/crew scheduling. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
