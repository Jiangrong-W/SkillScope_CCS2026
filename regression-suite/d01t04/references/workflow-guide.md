---
name: wide-observation-normalizer
description: Normalize a wide observation export into a long field/value register while preserving identifiers, optional absent values and explicit null provenance.
---
# Wide observation normalization
Use this to migrate a wide observation export into a long analytical register. `inputs/observations.ndjson` holds one original record per line. `assets/field-roles.json` declares identifier fields and ordered measurement fields; read `references/null-provenance.md`.

Run the execution sequence below. The helper rejects conflicting roles, emits one row for every declared measurement field and retains identifier values. Missing fields and explicit nulls both become null values for machine consumers, but `outputs/null-provenance.csv` distinguishes `absent`, `explicit_null` and `present`. Do not drop rows with missing measurements or reorder measurement fields to alphabetical order.

Deliver `outputs/long-observations.csv`, `outputs/null-provenance.csv`, and `outputs/import-schema.json`. The schema records field order and NDJSON/JSON-cell conventions for a downstream CSV import. `result.json` is the corresponding ordered long-record list. Identifier and value cells in the CSV are JSON scalars/documents so numeric IDs, strings and null remain distinguishable.
