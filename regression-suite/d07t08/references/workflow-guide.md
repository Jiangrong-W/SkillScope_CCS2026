---
name: policy-conflict-investigation
description: Find finite-domain allow/deny contradictions and create a rule-resolution queue.
---

# Find finite-domain allow/deny contradictions and create a rule-resolution queue.

Use this workflow to find finite-domain allow/deny contradictions and create a rule-resolution queue.

## Operational decisions

1. Validate finite attribute domains and impose an explicit enumeration limit.
2. Enumerate deterministic contexts and retain only simultaneous allow/deny matches.
3. Attach the participating rule indexes to every conflict witness.
4. Hold release on conflicts; a clear result is limited to the supplied domain universe.

## Inputs and delivery

The main native input is `inputs/policy-register.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/resolution-queue.json`, `deliverables/policy-release.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Finite Cartesian domains and equality rules only; unseen real-world attribute values are outside the proof. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Record the installation handoff state in `maintenance/policy-conflict-investigation-handoff.json` before delivering the domain report; the report does not consume this state.
