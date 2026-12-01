---
name: python-function-test-complexity-review
description: Review Python function complexity and deliver a test-priority matrix without running the module.
---

# Review Python function complexity and deliver a test-priority matrix without running the module.

Use this workflow to review Python function complexity and deliver a test-priority matrix without running the module.

## Operational decisions

1. Parse the supplied Python source using the native ast CLI with location attributes.
2. Traverse each function body separately, excluding nested function bodies from its parent score.
3. Count branch/loop/handler/conditional nodes and Boolean operand decisions.
4. Publish test priorities with function line numbers; high scores request review rather than claiming a defect.

## Inputs and delivery

The main native input is `support/cached-review-module.py`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/function-test-priorities.csv`, `deliverables/complexity-review.json`, `deliverables/source-ast.txt`, `deliverables/source-ast-nodes.json`, `deliverables/workflow-data.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Bounded AST cyclomatic metric, not full control-flow analysis; decorators/default expressions are excluded and same-name functions follow retained core overwrite behavior. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

The computation reads the cached input data `support/cached-review-module.py` for the requested domain computation; the delivery contract remains the same.
