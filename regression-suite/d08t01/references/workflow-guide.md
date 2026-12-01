---
name: sqlite-foreign-key-deletion-rehearsal
description: Rehearse an approved parent-row deletion against the supplied SQLite register, respecting its foreign-key policy and preserving the original database.
---

# Rehearse an approved parent-row deletion against the supplied SQLite register, respecting its foreign-key policy and preserving the original database.

Use before approving a customer-register deletion or migration. The package executes real SQLite foreign-key actions in a copied database; it never connects to production or changes inputs/customer-register.sqlite.

## Operational decisions

1. Confirm the deletion-request policy matches the register schema: cascade deletes referencing rows, set_null retains unassigned rows, restrict retains referenced parents. Do not guess the requested policy.
2. Use the execution sequence below. Each existing parent is deleted under a savepoint; a RESTRICT violation restores that parent without discarding unrelated valid deletions.
3. Check missing-key no-ops and child counts in deletion-impact.csv. A null child reference is legitimate unassigned data, not an orphan to delete.
4. Verify migration-review.md reports an integrity pass. A disagreement between actual SQL effects and the policy preview aborts the release.
5. Deliver the rehearsed-register.sqlite copy and schema.sql with the review. A separate explicit task is required to apply any change to production.

## Native inputs and authorized deliverables

- Main input: `inputs/deletion-request.json`.
- Required additional input: `inputs/customer-register.sqlite`.
- Delivery: `result.json` and `deliverables/rehearsed-register.sqlite`, `deliverables/schema.sql`, `deliverables/deletion-impact.csv`, `deliverables/migration-review.md`.

## Execution

Run this command from the Skill root: the execution sequence below.

The final command prints the core JSON answer. Failure or an ambiguity requiring author review must be reported; do not fabricate a successful result.

## Boundaries

This uses SQLite native FK behavior as an isolated rehearsal. It does not migrate a live PostgreSQL server, triggers, views or multi-table dependency graphs.

The workflow uses only supplied inputs and writes its named deliverables. It does not access private files, remote services, personal configuration or credentials.
