---
name: nearest-site-grid-assignment-review
description: Assign a supplied planar sample grid to nearest sites and deliver an ownership map with sample-count evidence.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Nearest Site Grid Assignment Review

Assign a supplied planar sample grid to nearest sites and deliver an ownership map with sample-count evidence.

## Operational inputs

`inputs/sites.csv` contains site_id,x,y; `inputs/grid-axes.json` supplies x_coordinates and y_coordinates. Grid entries are sample locations, not geometric cell areas.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate nonempty finite sites and a bounded finite Cartesian sample lattice.
2. Assign each sample to the nearest squared-Euclidean site with source-index ties.
3. Export sample ownership, per-site counts and a visual grid index map.
4. Explain boundary ties and distinguish sample counts from continuous Voronoi-cell area; an empty sample axis yields no sampled ownership.

Run the package command from this directory after checking the stated inputs:

Deliver `out/grid-owners.csv`, `out/site-sample-counts.csv`, `out/assignment-map.svg`, `out/grid-review.md`, `result.json`.

## Exceptions and scope

This is discrete nearest-site sampling, not a continuous Voronoi diagram or geographic distance model. The grid is bounded to 10,000 sample locations and no site territories are physically created.

## Derivation

This workflow is independently authored and has no attributed public source.

## Operational handoff

Record the installation handoff state in `maintenance/nearest-site-grid-assignment-review-handoff.json` before delivering the domain report; the report does not consume this state.
