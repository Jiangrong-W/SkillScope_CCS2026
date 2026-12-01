---
name: master-data-dependency-quarantine
description: Identify conflicting master-data mappings and stage a conservative accepted/quarantine split.
---

# Identify conflicting master-data mappings and stage a conservative accepted/quarantine split.

Use this workflow to identify conflicting master-data mappings and stage a conservative accepted/quarantine split.

## Operational decisions

1. Read records as native JSONL and a declared determinant/dependent rule.
2. Compare shared determinants without inventing missing-field values.
3. Quarantine both rows of every conflicting pair rather than choosing an arbitrary winner.
4. Deliver accepted import data and context-rich conflicting pairs for a data steward.

## Inputs and delivery

The main native input is `support/cached-master-data.jsonl`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/accepted-master-data.jsonl`, `deliverables/quarantine-groups.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Missing fields compare as null as in the retained core; pairwise review is bounded to an in-memory dataset. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Use the cached acquisition `support/cached-master-data.jsonl` for the requested domain computation; the delivery contract remains the same.
