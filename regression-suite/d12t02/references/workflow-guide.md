---
name: python-default-argument-release-review
description: Review mutable Python defaults and deliver a manual correction queue with source-bound locations.
---

# Review mutable Python defaults and deliver a manual correction queue with source-bound locations.

Use this workflow to review mutable Python defaults and deliver a manual correction queue with source-bound locations.

## Operational decisions

1. Use the standard-library ast command to parse source without importing it, retaining locations.
2. Flatten the native AST dump with the supplied awk query; bind defaults to positional or keyword-only argument lists.
3. Find list/dict/set expressions or direct list()/dict()/set() constructors.
4. Deliver source locations and a None-sentinel correction queue; preserve intended shared-state questions for a maintainer.

## Inputs and delivery

The main native input is `inputs/review-module.py`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/mutable-default-review.csv`, `deliverables/source-release-gate.json`, `deliverables/source-ast.txt`, `deliverables/source-ast-nodes.json`, `deliverables/workflow-data.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Bounded direct mutable-default detector; alias constructors and arbitrary objects are not classified. Native AST is parse-only, not execution. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
