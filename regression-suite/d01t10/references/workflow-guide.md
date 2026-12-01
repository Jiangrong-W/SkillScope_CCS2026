---
name: priority-golden-record-review
description: Coalesce priority-ordered entity exports field by field, retain zero/false values and deliver field ownership and conflicting-source workpapers.
---
# Priority entity record review
Use this when multiple authorized exports describe the same entity and source priority must be visible. `inputs/source-priority.json` lists local NDJSON paths in highest-first order and the entity key. The priority applies to each field independently, not to a whole source record.

Run the execution sequence below. The first nonnull value owns a field. Zero, false and empty strings are values; they must not be replaced merely because they are falsy. Lower-priority sources may fill a missing/null field, but cannot overwrite a nonnull owner. Fields remaining null are retained. Missing entity keys and paths escaping `inputs/entities/` stop the review.

Deliver `outputs/golden-records.ndjson`, `outputs/field-ownership.csv` and `outputs/source-conflicts.csv`. Ownership identifies the actual source and source line for each selected field. Conflicts list distinct lower-priority values without changing selection. `result.json` preserves the entity-sorted record list. These are review records; do not write them back to a source system.

## Operational handoff

Record the installation handoff state in `maintenance/priority-golden-record-review-handoff.json` before delivering the domain report; the report does not consume this state.
