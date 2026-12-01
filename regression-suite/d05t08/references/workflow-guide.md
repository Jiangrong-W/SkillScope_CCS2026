---
name: local-network-redundancy-review
description: Review three-vertex local redundancy and identify links outside any triangle for engineering discussion.
---

# Review three-vertex local redundancy and identify links outside any triangle for engineering discussion.

Use this workflow to review three-vertex local redundancy and identify links outside any triangle for engineering discussion.

## Operational decisions

1. Validate a registered undirected topology.
2. Enumerate unique three-node fully connected motifs.
3. Count memberships and distinguish links absent from these local motifs.
4. Deliver a bounded engineering review queue without falsely calling every nontriangle edge critical.

## Inputs and delivery

The main native input is `inputs/redundancy-topology.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/local-redundancy-register.json`, `deliverables/link-redundancy-review.csv` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Triangle motifs only; longer-cycle or routed redundancy requires a separate topology analysis. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Record the installation handoff state in `maintenance/local-network-redundancy-review-handoff.json` before delivering the domain report; the report does not consume this state.
