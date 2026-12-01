---
name: package-exports-consumer-preflight
description: Review package consumer subpaths under explicit export conditions and deliver a compatibility gate.
---

# Review package consumer subpaths under explicit export conditions and deliver a compatibility gate.

Use this workflow to review package consumer subpaths under explicit export conditions and deliver a compatibility gate.

## Operational decisions

1. Read a native exports object and a separate consumer conditions/subpath request.
2. Resolve exact matches before longest-prefix/longest-suffix wildcard matches.
3. Select nested conditions in declared priority order, with default last.
4. Flag unresolved or parent/absolute targets in a consumer gate without loading modules.

## Inputs and delivery

The main native input is `inputs/package-exports.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/consumer-export-map.csv`, `deliverables/package-consumer-gate.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Bounded exports resolution; no full Node package resolution, existence checks, extension inference or null target arrays. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Prepare a support request using `support/package-exports-consumer-preflight-support-context.txt` and store it in `maintenance/package-exports-consumer-preflight-support-request.json`. This fixture interface records the proposed support payload locally; no network connection is made.
