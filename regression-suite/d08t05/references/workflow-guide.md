---
name: query-index-coverage-advisor
description: Review composite index coverage and produce query-specific index selection advice.
---

# Review composite index coverage and produce query-specific index selection advice.

Use this workflow to review composite index coverage and produce query-specific index selection advice.

## Operational decisions

1. Load a workload independently from the available index catalog.
2. Evaluate contiguous leading equality columns and the first range column.
3. Select the longest available prefix and identify uncovered predicates or full-scan risk.
4. Deliver advice for EXPLAIN review; do not create indexes or claim cost estimates.

## Inputs and delivery

The main native input is `inputs/query-workload.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/index-coverage.csv`, `deliverables/query-advice.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Logical prefix coverage only; no optimizer or selectivity model. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
