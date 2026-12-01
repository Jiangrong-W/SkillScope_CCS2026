---
name: build-variable-expansion-release
description: Prepare expanded build variables and a blocked-variable queue without evaluating shell commands.
---

# Prepare expanded build variables and a blocked-variable queue without evaluating shell commands.

Use this workflow to prepare expanded build variables and a blocked-variable queue without evaluating shell commands.

## Operational decisions

1. Read variable definitions and requested exports as data.
2. Expand only supported identifier references recursively with active-stack cycle detection.
3. Isolate undefined/cyclic variables while retaining other successful values.
4. Deliver a build config and gate without interpreting substitutions as shell code.

## Inputs and delivery

The main native input is `support/cached-build-variables.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/expanded-variables.csv`, `deliverables/variable-release-gate.json`, `deliverables/expanded-build-config.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Not Make or shell expansion; command substitutions, automatic variables and functions are not executed. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Use the cached acquisition `support/cached-build-variables.json` for the requested domain computation; the delivery contract remains the same.
