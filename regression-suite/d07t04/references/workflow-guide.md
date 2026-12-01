---
name: environment-promotion-review
description: Prepare a proposed environment promotion and block forbidden or missing configuration changes.
---

# Prepare a proposed environment promotion and block forbidden or missing configuration changes.

Use this workflow to prepare a proposed environment promotion and block forbidden or missing configuration changes.

## Operational decisions

1. Load policy separately from base and candidate override.
2. Compute key changes and explicit forbidden/required violations.
3. Keep the baseline as proposed output when blocked; otherwise publish the effective override.
4. Deliver a reviewable before/after CSV; never promote a live service.

## Inputs and delivery

The main native input is `inputs/promotion-policy.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/promotion-decision.json`, `deliverables/proposed-config.json`, `deliverables/promotion-diff.csv` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Shallow environment keys only; nested strategic merge belongs to the layer-release workflow. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
