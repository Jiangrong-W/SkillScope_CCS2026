---
name: two-cohort-oncall-roster-review
description: Prepare two alternating on-call cohorts from a conflict register and hold impossible rosters.
---

# Prepare two alternating on-call cohorts from a conflict register and hold impossible rosters.

Use this workflow to prepare two alternating on-call cohorts from a conflict register and hold impossible rosters.

## Operational decisions

1. Load a real person/conflict register and validate edge endpoints.
2. Color each disconnected conflict component into alternating cohorts.
3. Hold the whole roster on a same-cohort conflict; never publish a partial coloring as approved.
4. Deliver a native roster CSV, conflict DOT and scheduling approval gate.

## Inputs and delivery

The main native input is `inputs/cohort-conflicts.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/cohort-roster.csv`, `deliverables/roster-gate.json`, `deliverables/conflict-topology.dot` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Only pairwise cannot-share-cohort constraints; no labor rules or individual shift availability solver. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
