---
name: nearest-survey-observation-review
description: Find the nearest pair in a supplied survey observation register and issue an ID-linked spacing review.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Nearest Survey Observation Review

Find the nearest pair in a supplied survey observation register and issue an ID-linked spacing review.

## Operational inputs

`inputs/observations.csv` has observation_id,x,y with unique IDs and finite local-planar coordinates. At least two observations are required; identical coordinates are allowed.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate observation IDs and local coordinate units.
2. Find the smallest Euclidean spacing while preserving source-row provenance.
3. Break equal-distance ties by the earliest pair of original row indices.
4. Flag coincident observations for survey-quality review; geometric coincidence is not automatically a duplicate record to delete.

Run the package command from this directory after checking the stated inputs:

Deliver `out/nearest-pair.csv`, `out/nearest-pair.geojson`, `out/spacing-review.md`, `result.json`.

## Exceptions and scope

The metric is Euclidean in supplied Cartesian units, not geodesic distance. Fewer than two records stop spacing analysis. No survey records are deleted or merged.

## Derivation

This workflow is independently authored and has no attributed public source.
