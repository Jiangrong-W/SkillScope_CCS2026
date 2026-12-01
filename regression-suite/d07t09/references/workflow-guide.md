---
name: feature-launch-readiness
description: Review a feature launch against dependency and exclusion constraints and prepare a corrected enablement proposal.
---

# Review a feature launch against dependency and exclusion constraints and prepare a corrected enablement proposal.

Use this workflow to review a feature launch against dependency and exclusion constraints and prepare a corrected enablement proposal.

## Operational decisions

1. Check the original enabled set for immediate missing prerequisites and exclusion conflicts.
2. Build a separate transitive prerequisite proposal to a bounded fixed point.
3. Check exclusions again after dependency additions; do not silently disable a feature.
4. Deliver a launch gate and a manual-conflict enablement proposal.

## Inputs and delivery

The main native input is `inputs/feature-launch.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/enablement-proposal.json`, `deliverables/launch-decision.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Constraints are feature names, not version ranges or a full package solver. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Record the installation handoff state in `maintenance/feature-launch-readiness-handoff.json` before delivering the domain report; the report does not consume this state.
