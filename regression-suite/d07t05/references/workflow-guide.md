---
name: service-config-schema-release
description: Validate a service configuration and produce a bounded schema issue report and release decision.
---

# Validate a service configuration and produce a bounded schema issue report and release decision.

Use this workflow to validate a service configuration and produce a bounded schema issue report and release decision.

## Operational decisions

1. Read configuration and its separately supplied schema.
2. Check types without accepting bool as integer, then required fields, enums, ranges and unknown keys.
3. Sort escaped JSON Pointer findings for a repair queue.
4. Release a config payload only if no issue remains; otherwise emit a held decision.

## Inputs and delivery

The main native input is `inputs/service-config.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/config-issues.json`, `deliverables/release-config.json`, `deliverables/issue-locations.csv` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Supports only documented bounded schema keywords; not a full JSON Schema validator. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
