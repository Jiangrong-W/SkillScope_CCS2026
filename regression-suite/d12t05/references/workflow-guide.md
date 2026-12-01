---
name: python-public-api-contract
description: Extract a public Python API contract and create a consumer-facing interface reference.
---

# Extract a public Python API contract and create a consumer-facing interface reference.

Use this workflow to extract a public Python API contract and create a consumer-facing interface reference.

## Operational decisions

1. Parse top-level public functions and skip private names.
2. Preserve parameter kinds and annotation AST text.
3. Generate an interface reference with return annotations.
4. List missing annotations for maintainers without inventing types.

## Inputs and delivery

The main native input is `inputs/review-module.py`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/public-api.md`, `deliverables/interface-gaps.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

No class methods, dynamic exports, overload interpretation or runtime type inference. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
