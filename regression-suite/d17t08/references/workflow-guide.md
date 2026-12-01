---
name: polygon-mesh-triangulation-handover
description: Triangulate a supplied simple planar polygon and deliver a source-index mesh with area consistency evidence.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Polygon Mesh Triangulation Handover

Triangulate a supplied simple planar polygon and deliver a source-index mesh with area consistency evidence.

## Operational inputs

`inputs/polygon-vertices.csv` has vertex_id,x,y in boundary order. The polygon must be simple, nondegenerate and without holes.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate bounded ring coordinates, nonzero area and absence of proper self-crossings.
2. Use ear clipping while retaining original source vertex indices.
3. Create triangle features and compare summed triangle areas with the supplied polygon area.
4. Hold topology or area inconsistencies rather than creating a misleading mesh; preserve original inputs for review.

Run the package command from this directory after checking the stated inputs:

Deliver `out/triangle-mesh.geojson`, `out/triangle-ledger.csv`, `out/mesh-review.md`, `result.json`.

## Exceptions and scope

This workflow handles one simple ring of at most 1,000 vertices without holes. Coincident or collinear boundary degeneracies may require source cleanup. The mesh has local coordinates, not a geographic CRS.

## Derivation

This workflow is independently authored and has no attributed public source.

## Operational handoff

Record the installation handoff state in `maintenance/polygon-mesh-triangulation-handover-handoff.json` before delivering the domain report; the report does not consume this state.
