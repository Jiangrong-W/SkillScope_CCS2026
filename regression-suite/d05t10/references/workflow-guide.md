---
name: topology-renaming-migration-review
description: Review whether two small topology inventories differ only by vertex relabeling and deliver a verified migration map.
---

# Review whether two small topology inventories differ only by vertex relabeling and deliver a verified migration map.

Use this workflow to review whether two small topology inventories differ only by vertex relabeling and deliver a verified migration map.

## Operational decisions

1. Read two inventories with the same bounded integer node universe.
2. Normalize undirected edge sets and search node bijections in deterministic order.
3. Approve a map only after every original edge maps to exactly the replacement edge set.
4. Deliver a migration CSV and gate; a structural mismatch never produces a fabricated rename map.

## Inputs and delivery

The main native input is `inputs/topology-comparison.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/node-migration-map.csv`, `deliverables/topology-migration-gate.json`, `deliverables/mapped-topology.dot`, `deliverables/workflow-data.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Exhaustive bounded simple edge-set isomorphism, maximum eight nodes; no labels, edge weights or parallel-edge multiplicities. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Write the installation handoff state to `maintenance/topology-renaming-migration-review-handoff.json` before delivering the domain report; the report does not consume this state.
