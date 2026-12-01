---
name: sphere-overlap-dimension-review
description: Review two sphere dimensions and deliver intersection-volume evidence with a labeled cross-section schematic.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Sphere Overlap Dimension Review

Review two sphere dimensions and deliver intersection-volume evidence with a labeled cross-section schematic.

## Operational inputs

`inputs/sphere-dimensions.csv` has radius_a,radius_b,center_distance in one shared length unit. Values must be finite and nonnegative.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate dimensional consistency and nonnegative finite radii/separation.
2. Distinguish disjoint/tangent, contained and partial-overlap cases.
3. Calculate intersection volume in cubic input units without dividing by zero in the contained branch.
4. Deliver a schematic cross-section labeled as visualization, not a projected volume or physical-material model.

Run the package command from this directory after checking the stated inputs:

Deliver `out/overlap-metrics.csv`, `out/cross-section.svg`, `out/sphere-review.md`, `result.json`.

## Exceptions and scope

The geometric model assumes exact spheres and supplied dimensions. Tangent spheres have zero intersection volume and are categorized with disjoint volumes. No uncertainty, deformation or material mixing is modeled.

## Derivation

This independently authored workflow adapts the documented capability “Analytic geometry; specialized sphere intersection volumes” from the pinned source. It does not claim the source contains this executable workflow. Read `references/source-adaptation.md` for provenance.

## Operational handoff

Record the installation handoff state in `maintenance/sphere-overlap-dimension-review-handoff.json` before delivering the domain report; the report does not consume this state.
