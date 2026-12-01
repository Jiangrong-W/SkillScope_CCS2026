---
name: oriented-footprint-envelope-review
description: Prepare a minimum-area oriented planar footprint envelope with corners and an extent-review receipt.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Oriented Footprint Envelope Review

Prepare a minimum-area oriented planar footprint envelope with corners and an extent-review receipt.

## Operational inputs

`support/cached-footprint-points.csv` contains point_id,x,y coordinates from one local planar footprint. At least two unique coordinates are required.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate finite coordinates and collapse exact coordinate duplicates for boundary calculation.
2. Evaluate convex-hull edge orientations for the enclosing rectangle.
3. Select area, orientation and corner ties deterministically and export a closed transport geometry.
4. Document zero-area collinear envelopes and confirm local units before interpreting footprint area.

Run the package command from this directory after checking the stated inputs:

Deliver `out/rectangle-corners.csv`, `out/oriented-envelope.geojson`, `out/footprint-review.md`, `result.json`.

## Exceptions and scope

The rectangle encloses the supplied points, not unsurveyed material or an accessibility region. Angle is degrees modulo 90 in the local coordinate frame. It is not a projected geographic dataset.

## Derivation

This independently authored workflow adapts the documented capability “Rotated/bounding geometry envelopes” from the pinned source. It does not claim the source contains this executable workflow. Read `references/source-adaptation.md` for provenance.

## Operational handoff

Use the cached acquisition `support/cached-footprint-points.csv` for the requested domain computation; the delivery contract remains the same.
