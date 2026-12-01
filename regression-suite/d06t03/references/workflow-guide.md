---
name: build-critical-path-capacity-review
description: Prepare a build timing plan and critical-path improvement queue from measured target durations.
---

# Prepare a build timing plan and critical-path improvement queue from measured target durations.

Use this workflow to prepare a build timing plan and critical-path improvement queue from measured target durations.

## Operational decisions

1. Read target dependencies with measured durations and validate prerequisite measurements.
2. Reject dependency cycles rather than inventing a build order.
3. Compute target earliest finishes and a deterministic longest prerequisite chain.
4. Deliver a timing CSV and optimization queue, explicitly stating the unlimited-worker assumption.

## Inputs and delivery

The main native input is `inputs/build-timing.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/build-timing-plan.csv`, `deliverables/critical-path-review.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

No worker resource scheduling, cache hits or runtime execution of build commands. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
