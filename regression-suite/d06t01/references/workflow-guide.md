---
name: incremental-build-impact-release-review
description: Review an incremental build change and deliver its affected-target plan with explicit cycle and unknown-source gates.
---

# Review an incremental build change and deliver its affected-target plan with explicit cycle and unknown-source gates.

Use this workflow to review an incremental build change and deliver its affected-target plan with explicit cycle and unknown-source gates.

## Operational decisions

1. Read a native SQLite snapshot of build dependencies and changed resources.
2. Use a recursive UNION query to traverse reverse dependencies, terminating even on cycles.
3. Identify affected dependency cycles and unknown changed paths independently.
4. Deliver an impacted-target CSV and held/ready build plan without invoking compilers.

## Inputs and delivery

The main native input is `inputs/build-state.sqlite`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/impact-register.csv`, `deliverables/build-cycles.json`, `deliverables/incremental-build-plan.json`, `deliverables/impact-register.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Declared build dependency snapshot only; no dynamic include discovery, real compilation, or filesystem change detection. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
