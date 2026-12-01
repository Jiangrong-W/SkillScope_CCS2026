---
name: vendor-tree-topology-import
description: Import a compact labeled tree topology into an engineering edge list and DOT diagram.
---

# Import a compact labeled tree topology into an engineering edge list and DOT diagram.

Use this workflow to import a compact labeled tree topology into an engineering edge list and DOT diagram.

## Operational decisions

1. Validate vendor tree label count, range and exact code length.
2. Decode the deterministic compact tree representation.
3. Assign engineering leaf/junction roles from actual link degrees.
4. Deliver an edge CSV and DOT diagram for import review.

## Inputs and delivery

The main native input is `inputs/vendor-tree-code.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/imported-tree-links.csv`, `deliverables/topology-import-register.json`, `deliverables/imported-tree.dot` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Labeled tree representation only; no arbitrary cyclic topology or physical device inventory. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Record the installation handoff state in `maintenance/vendor-tree-topology-import-handoff.json` before delivering the domain report; the report does not consume this state.
