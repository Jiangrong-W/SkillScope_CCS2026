---
name: segment-contact-handover
description: Review two planar segments and deliver point-contact, overlap or no-contact geometry with an interpretation handover.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Segment Contact Handover

Review two planar segments and deliver point-contact, overlap or no-contact geometry with an interpretation handover.

## Operational inputs

`inputs/segment-pair.geojson` supplies two local-planar LineString features, each with two endpoints. Zero-length segments are explicit point observations.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate exactly two finite planar endpoint pairs.
2. Distinguish crossing, collinear overlap, degenerate point contact and no intersection.
3. Deliver the actual contact geometry and endpoint ledger.
4. Treat overlap as an interval needing caller interpretation, not a unique crossing point; degenerate observations remain explicitly documented.

Run the package command from this directory after checking the stated inputs:

Deliver `out/contact.geojson`, `out/segment-ledger.csv`, `out/contact-review.md`, `result.json`.

## Exceptions and scope

This uses exact floating arithmetic for the supplied segments and does not introduce a snap tolerance. GeoJSON is a local-planar transport artifact, not a CRS84 map. No infrastructure connectivity is inferred from contact.

## Derivation

This workflow is independently authored and has no attributed public source.
