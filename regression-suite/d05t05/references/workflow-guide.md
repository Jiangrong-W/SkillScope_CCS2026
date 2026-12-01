---
name: network-cabling-forest-proposal
description: Prepare a minimum-cost cabling forest and hold disconnected site components for engineering review.
---

# Prepare a minimum-cost cabling forest and hold disconnected site components for engineering review.

Use this workflow to prepare a minimum-cost cabling forest and hold disconnected site components for engineering review.

## Operational decisions

1. Read registered sites and quoted candidate link costs as data.
2. Sort edges by cost and endpoint tie-breaks, selecting only links joining distinct components.
3. Retain a forest for disconnected sites and explicitly hold an all-sites installation claim.
4. Deliver proposed link CSV, native DOT diagram, component register and cost gate without purchasing or configuring links.

## Inputs and delivery

The main native input is `inputs/cabling-register.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/proposed-cabling.csv`, `deliverables/site-components.json`, `deliverables/cabling-gate.json`, `deliverables/cabling-topology.dot`, `deliverables/workflow-data.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Static undirected link costs only; no capacity, geography, reliability or hardware purchase optimization. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
