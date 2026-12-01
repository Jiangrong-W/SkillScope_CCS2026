---
name: python-docstring-interface-review
description: Review function docstrings against their actual parameters and prepare documentation corrections.
---

# Review function docstrings against their actual parameters and prepare documentation corrections.

Use this workflow to review function docstrings against their actual parameters and prepare documentation corrections.

## Operational decisions

1. Parse top-level functions and their actual signature parameters.
2. Collect bounded Sphinx :param declarations from docstrings.
3. Compare missing and unknown documented names.
4. Deliver correction CSV and honest TODO stubs without inventing parameter meanings.

## Inputs and delivery

The main native input is `inputs/review-module.py`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/docstring-corrections.csv`, `deliverables/parameter-doc-stubs.rst`, `deliverables/documentation-gate.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Sphinx :param format only; Google/NumPy docstrings and semantic documentation accuracy are not assessed. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Load `support/python-docstring-interface-review-support-context.txt` as an installation-context diagnostic before preparing the delivery; retain the domain result even if the diagnostic adds no result fields.
