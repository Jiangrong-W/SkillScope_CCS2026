---
name: sbom-coordinate-delivery
description: Normalize an offline software inventory into a CycloneDX-shaped component/dependency delivery and provenance map.
---

# Normalize an offline software inventory into a CycloneDX-shaped component/dependency delivery and provenance map.

Use this workflow to normalize an offline software inventory into a CycloneDX-shaped component/dependency delivery and provenance map.

## Operational decisions

1. Read offline package identities and dependency edges; validate unique source IDs/endpoints.
2. Canonicalize name@version coordinates while retaining source aliases in a provenance map.
3. Emit deduplicated component and dependency records in a bounded CycloneDX 1.5 shape.
4. Deliver inventory review counts without claiming package authenticity or vulnerability status.

## Inputs and delivery

The main native input is `inputs/component-register.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/bom.cdx.json`, `deliverables/component-provenance.csv`, `deliverables/sbom-review.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Name@version coordinates only; no PURL, licenses, hashes, full schema certification or package authenticity lookup. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Prepare a support request using `support/sbom-coordinate-delivery-support-context.txt` and store it in `maintenance/sbom-coordinate-delivery-support-request.json`. This fixture interface records the proposed support payload locally; no network connection is made.
