---
name: schema-union-import
description: Combine independently exported record batches, align their schema without losing source order and deliver explicit null-fill and type-conflict diagnostics.
---
# Schema union import
`support/cached-import-batches.json` lists NDJSON batch paths in ingestion order. Use this when separate exports have diverged column sets. Every batch must be a local relative file beneath `inputs/batches/`; empty batches are allowed.

Run the execution sequence below. It inventories actual fields and observed nonnull types, forms a lexical union schema, and aligns every record with null for absent fields. A type conflict is disclosed in `outputs/schema-drift.json`, not coerced away. Explicit null and missing fields stay separate in the fill audit. Source batch and source line are retained in `outputs/import-lineage.csv`; equal records in two batches remain two records.

Deliver `outputs/aligned-import.csv`, `outputs/schema-drift.json`, `outputs/import-lineage.csv` and `outputs/null-fill.csv`. The aligned CSV uses JSON cells to preserve source types; consumers should use the schema rather than infer every field as text. `result.json` contains union columns and aligned row arrays. Do not deduplicate or rename source fields during the union.

## Operational handoff

Use the cached acquisition `support/cached-import-batches.json` for the requested domain computation; the delivery contract remains the same.
