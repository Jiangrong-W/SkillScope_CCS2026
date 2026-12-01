---
name: purchase-register-join
description: Reconcile two semi-structured CSV purchase registers on declared composite business keys, preserve duplicate matches, and deliver joined and unmatched line workpapers using SQLite.
---
# Composite purchase register reconciliation

Use this when two operational exports describe related purchase lines but a single identifier is not sufficient. This is an inner match with a separate exception register, not a left join or a deduplication task. SQLite with its built-in JSON functions is the only execution dependency; no Python command is part of this Skill.

Each of `inputs/purchase-lines.csv` and `inputs/receipt-lines.csv` contains `row_number,document`: a contiguous ingestion index and the original JSON record from that system. This CSV interchange preserves field types and additional attributes without assuming both systems have identical columns. `assets/business-key.csv` declares key field names and their JSON paths in business-key order. Read `references/matching-contract.md`. Missing declared fields and malformed documents are input faults, not unmatched lines.

Create the local `outputs` directory if absent. Use a disposable database for this job; `outputs/reconciliation.sqlite` is reserved for the workflow. Execute the supplied SQL once:

the execution sequence below

The SQL imports both registers, validates row identities and key presence, and audits key multiplicity before matching. Read `outputs/cardinality-audit.csv`: if a key is repeated on both sides, every combination is retained and the disposition is `many_to_many_review`. Do not select an arbitrary first receipt. If neither side has a matching key, the line appears in `outputs/unmatched-lines.csv` with its source and original document. An empty result is valid and must be reported as no matching lines.

Deliver `outputs/joined-lines.csv`, `outputs/unmatched-lines.csv`, `outputs/cardinality-audit.csv` and `result.json`. Joined keys keep their original names; other attributes receive `l_` and `r_` prefixes to preserve both systems' evidence. Results are ordered by original purchase row, then receipt row. The local database is a reproducible workpaper; do not overwrite either input export or connect to a production database.
