---
name: network-single-link-failure-review
description: Review single-link failures in an infrastructure topology and deliver cut impact evidence.
---

# Review single-link failures in an infrastructure topology and deliver cut impact evidence.

Use this workflow to review single-link failures in an infrastructure topology and deliver cut impact evidence.

## Operational decisions

1. Read registered infrastructure nodes and physical link occurrences.
2. Find bridge edges with edge-identity-aware traversal, preserving parallel links.
3. Remove each bridge in an isolated topology and enumerate its two separated components.
4. Deliver a redundancy work queue and DOT topology without contacting devices.

## Inputs and delivery

The main native input is `inputs/network-topology.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/single-link-failure-impact.json`, `deliverables/critical-link-queue.csv`, `deliverables/network-topology.dot` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Undirected link topology only; no routed reachability, capacity or correlated multi-link failures. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
