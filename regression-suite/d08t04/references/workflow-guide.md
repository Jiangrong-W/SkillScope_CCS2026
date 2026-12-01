---
name: schema-column-rename-review
description: Prepare a safe schema rename plan with synchronized key constraints or a blocked decision.
---

# Prepare a safe schema rename plan with synchronized key constraints or a blocked decision.

Use this workflow to prepare a safe schema rename plan with synchronized key constraints or a blocked decision.

## Operational decisions

1. Read a schema catalog and explicit old-to-new mapping.
2. Reject missing source columns and collisions before changing any constraint.
3. Apply accepted names to column order, primary key and foreign-key local columns.
4. Generate safely quoted SQL for a review_table placeholder only when the plan is valid.

## Inputs and delivery

The main native input is `inputs/schema-catalog.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/proposed-schema.json`, `deliverables/rename-migration.sql`, `deliverables/schema-gate.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

DDL is a proposal for a placeholder table; database-specific dependency objects require additional DBA review. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
