---
name: polygon-query-location-review
description: Classify supplied planar query points against a polygon boundary and deliver a boundary-aware location ledger.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Polygon Query Location Review

Classify supplied planar query points against a polygon boundary and deliver a boundary-aware location ledger.

## Operational inputs

`inputs/boundary.geojson` is one local-planar Polygon feature; `inputs/query-points.ndjson` records ordered [x,y] queries. Coordinates are in one supplied Cartesian space.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate one simple polygon and ordered planar query coordinates.
2. Check exact segment bounds with a 1e-12 cross-product boundary threshold.
3. Use ray crossing for interior status, preserving boundary as its own category.
4. Review boundary queries separately from inside/outside classifications; no routing, elevation or geographic projection is inferred.

Run the package command from this directory after checking the stated inputs:

Deliver `out/point-relations.csv`, `out/location-review.md`, `result.json`.

## Exceptions and scope

This instruction-only native jq workflow handles a single polygon ring without holes. The tolerance is in the supplied coordinate scale and should be reviewed for different units. It is not a geographic containment service.

## Derivation

This independently authored workflow adapts the documented capability “Spatial point/polygon containment” from the pinned source. It does not claim the source contains this executable workflow. Read `references/source-adaptation.md` for provenance.
