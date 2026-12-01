---
name: polygon-window-clipping-handover
description: Clip a supplied planar polygon to a rectangular review window and deliver the retained geometry and area ledger.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Polygon Window Clipping Handover

Clip a supplied planar polygon to a rectangular review window and deliver the retained geometry and area ledger.

## Operational inputs

`inputs/source-polygon.csv` has vertex,x,y in ring order; `inputs/window.csv` has xmin,ymin,xmax,ymax. Units are local Cartesian units.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate ring order, finite coordinates and ordered window bounds.
2. Clip successively against four inclusive rectangular boundaries.
3. Export retained vertices and local square-unit area, distinguishing a fully outside polygon from a nonempty clip.
4. Review boundary-touching and degenerate outputs before downstream geometry use; the operation does not repair invalid input topology.

Run the package command from this directory after checking the stated inputs:

Deliver `out/clipped-polygon.geojson`, `out/clipped-vertices.csv`, `out/clipping-review.md`, `result.json`.

## Exceptions and scope

This rectangular Sutherland-Hodgman workflow assumes a simple polygon and uses local planar coordinates. A polygon that produces disconnected components requires a different topology-preserving geometry tool.

## Derivation

This workflow is independently authored and has no attributed public source.
