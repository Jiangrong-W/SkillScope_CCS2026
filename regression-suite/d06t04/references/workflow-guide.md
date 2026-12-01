---
name: offline-dependency-lockfile-review
description: Resolve an offline package catalog into a reviewed dependency lockfile or an unsatisfied release decision.
---

# Resolve an offline package catalog into a reviewed dependency lockfile or an unsatisfied release decision.

Use this workflow to resolve an offline package catalog into a reviewed dependency lockfile or an unsatisfied release decision.

## Operational decisions

1. Read a root dependency request separately from an offline version catalog.
2. Reject unsupported version syntax rather than treating unknown constraints as unconstrained.
3. Backtrack over newest compatible versions and enforce transitive constraints against already selected versions.
4. Deliver a concrete lockfile or held release gate without installing packages.

## Inputs and delivery

The main native input is `inputs/package-request.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/dependency-lock.json`, `deliverables/dependency-release-gate.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Numeric three-part versions and comparison conjunctions only; no prerelease, OR, peer dependencies or registry trust validation. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
