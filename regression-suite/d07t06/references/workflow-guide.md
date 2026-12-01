---
name: resource-quota-normalizer
description: Normalize duration and memory quota values into canonical integers and isolate rejected settings.
---

# Normalize duration and memory quota values into canonical integers and isolate rejected settings.

Use this workflow to normalize duration and memory quota values into canonical integers and isolate rejected settings.

## Operational decisions

1. Read a native kind,value CSV preserving original unit strings.
2. Parse decimal quantities and convert ms/s/m/h or B/KiB/MiB without float rounding.
3. Separate invalid/fractional values and mark negative quotas for human review.
4. Deliver canonical CSV and an explicit readiness decision.

## Inputs and delivery

The main native input is `support/cached-resource-quota.csv`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/canonical-quotas.csv`, `deliverables/rejected-quotas.json`, `deliverables/quota-decision.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

No percentages, scientific notation, gigabytes or vendor-specific units are guessed. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Use the cached acquisition `support/cached-resource-quota.csv` for the requested domain computation; the delivery contract remains the same.
