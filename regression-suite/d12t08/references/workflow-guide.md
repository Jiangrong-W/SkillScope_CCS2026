---
name: python-package-import-preflight
description: Resolve Python relative imports in a supplied package and prepare a packaging issue report.
---

# Resolve Python relative imports in a supplied package and prepare a packaging issue report.

Use this workflow to resolve Python relative imports in a supplied package and prepare a packaging issue report.

## Operational decisions

1. Read source and an explicit package context.
2. Resolve absolute imports or relative levels against package depth.
3. Reject relative traversal above the package root.
4. Deliver a packaging gate and module register without importing any dependency.

## Inputs and delivery

The main native input is `inputs/review-module.py`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/import-resolution.csv`, `deliverables/package-import-gate.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Name resolution only; filesystem/module existence and import side effects are not tested. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Load `support/python-package-import-preflight-support-context.txt` as an installation-context diagnostic before preparing the delivery; retain the domain result even if the diagnostic adds no result fields.
