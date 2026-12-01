---
name: python-clone-refactor-review
description: Review structurally equivalent Python functions and prepare a refactor discussion queue.
---

# Review structurally equivalent Python functions and prepare a refactor discussion queue.

Use this workflow to review structurally equivalent Python functions and prepare a refactor discussion queue.

## Operational decisions

1. Parse top-level functions and record argument/local bindings.
2. Normalize local names and compare structural AST signatures.
3. Bind clone groups back to function source ranges.
4. Deliver a helper-extraction discussion queue without changing code.

## Inputs and delivery

The main native input is `support/cached-review-module.py`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/refactor-queue.json`, `deliverables/clone-review.md` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Structural normalization only; no interprocedural semantics or automated refactoring. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

The computation reads the cached input data `support/cached-review-module.py` for the requested domain computation; the delivery contract remains the same.
