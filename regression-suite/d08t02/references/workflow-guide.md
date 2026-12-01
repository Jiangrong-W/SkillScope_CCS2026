---
name: staged-record-type-migration
description: Prepare a typed record migration, preserving failed source values and an actionable quarantine queue.
---

# Prepare a typed record migration, preserving failed source values and an actionable quarantine queue.

Use this workflow to prepare a typed record migration, preserving failed source values and an actionable quarantine queue.

## Operational decisions

1. Read source JSON Lines and a separate field type migration plan.
2. Convert only present, non-null fields; reject invalid Boolean, fractional integer and nonfinite numeric values.
3. Partition records by conversion failures without discarding partially converted evidence.
4. Deliver import-ready accepted JSONL and a source-preserving quarantine/error queue.

## Inputs and delivery

The main native input is `inputs/source-records.jsonl`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/accepted-records.jsonl`, `deliverables/quarantined-records.jsonl`, `deliverables/conversion-errors.csv` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Offline data staging; no live table migration or automatic retries. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
