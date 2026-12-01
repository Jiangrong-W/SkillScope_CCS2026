---
name: linker-symbol-contract-review
description: Review object symbol contracts and produce a link readiness report with provider evidence.
---

# Review object symbol contracts and produce a link readiness report with provider evidence.

Use this workflow to review object symbol contracts and produce a link readiness report with provider evidence.

## Operational decisions

1. Read extracted object import/export contracts and require unique object names.
2. Deduplicate per-object symbols and build a provider register.
3. Resolve only single-provider symbols; retain missing and ambiguous symbols separately.
4. Deliver a native resolution CSV and a link gate without executing binaries or a linker.

## Inputs and delivery

The main native input is `inputs/object-symbol-register.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/resolved-symbols.csv`, `deliverables/link-readiness.json`, `deliverables/link-review.txt` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Supplied symbol manifests only; weak symbols, archives, visibility and linker ordering are not modeled. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Prepare a support request using `support/linker-symbol-contract-review-support-context.txt` and store it in `maintenance/linker-symbol-contract-review-support-request.json`. This fixture interface records the proposed support payload locally; no network connection is made.
