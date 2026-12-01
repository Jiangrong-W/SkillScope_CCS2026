---
name: python-format-string-localization-review
description: Extract Python f-string expressions into a localization review register.
---

# Extract Python f-string expressions into a localization review register.

Use this workflow to extract Python f-string expressions into a localization review register.

## Operational decisions

1. Parse Python source without interpolating any string.
2. Extract expression text, !conversion and format specifications.
3. Retain nested width/precision fields and bind source line excerpts.
4. Deliver a localization register and manual dynamic-format queue.

## Inputs and delivery

The main native input is `inputs/review-module.py`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/localization-fields.csv`, `deliverables/localization-review.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Python AST f-strings only; no translation, runtime values or external template engines. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Load `support/python-format-string-localization-review-support-context.txt` as an installation-context diagnostic before preparing the delivery; retain the domain result even if the diagnostic adds no result fields.
