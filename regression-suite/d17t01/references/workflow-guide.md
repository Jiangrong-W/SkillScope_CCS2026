---
name: planar-survey-display-envelope
description: Build a convex display envelope for local planar survey points and deliver GeoJSON, SVG and a coordinate-quality review.
---

Use this package when A survey point CSV needs an offline extent visualization with duplicates and degenerate geometry documented.

# Planar survey display envelope

Create an extent visualization for a supplied planar point cloud. Read `references/display-contract.md` first: a convex hull can span unsurveyed regions, water or barriers and must not be presented as a reachable service area.

## Coordinate contract

`inputs/survey-points.csv` has `point_id,x,y`. IDs identify observations, while x/y are finite numeric coordinates in one local planar coordinate space. Repeated coordinates are permitted and counted. Confirm the coordinate space before using the result; latitude/longitude is not silently projected or converted.

## Workflow

1. Check that the CSV describes the requested survey, the point IDs are unique and the units are consistent. Obtain corrected input for missing or nonfinite coordinates.
2. Run:

   

3. Review `out/coordinate-review.csv` for duplicate observations and which unique coordinates become envelope vertices. The monotone-chain boundary removes intermediate collinear points and starts at the smallest x/y coordinate.
4. Inspect `out/envelope.svg`. An empty cloud has no geometry, one unique coordinate has a Point, a collinear cloud has a LineString, and a nondegenerate cloud has a closed Polygon in `out/envelope.geojson`.
5. Deliver the SVG and GeoJSON with `out/survey-review.md` and `result.json`. Label the output as a local-planar display envelope and include the area in square coordinate units.

The script rejects duplicate observation IDs and nonfinite coordinates. It does not infer routing, accessibility, geographic projection or survey accuracy. Geometric degeneracy is a valid documented outcome, not a reason to invent area.

## Adaptation

The pinned GeoMaster reference discusses convex hull visualization envelopes and explicitly warns about inaccessible regions. This independently written package implements that limited display purpose with offline CSV input, geometry-type branches and a review ledger. See `references/source-adaptation.md`.
