---
name: python-dynamic-evaluation-audit
description: Audit direct eval/exec call sites and prepare a manual remediation queue.
---

# Audit direct eval/exec call sites and prepare a manual remediation queue.

Use this workflow to audit direct eval/exec call sites and prepare a manual remediation queue.

## Operational decisions

1. Parse the module without executing source.
2. Locate direct eval/exec calls and classify their first argument.
3. Preserve the source excerpt and distinguish literal-code from dynamic-input review.
4. Deliver remediation guidance without automatically rewriting behavior.

## Inputs and delivery

The main native input is `inputs/review-module.py`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/dynamic-code-calls.csv`, `deliverables/evaluation-remediation.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Direct AST Name calls only; no alias resolution, taint tracking or exploit confirmation. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
