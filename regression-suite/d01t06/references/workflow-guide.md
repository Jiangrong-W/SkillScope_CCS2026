---
name: occurrence-withdrawal-register
description: Apply withdrawal occurrences to a received-record bag, retain source order and expose excess withdrawals with a native SQL workpaper.
---
# Occurrence withdrawal reconciliation
Use this to remove recorded withdrawal occurrences from a received-record register. It is bag subtraction, not a set difference: withdrawing one occurrence cannot remove every duplicate.

`support/cached-received-records.csv` and `inputs/withdrawal-records.csv` have contiguous `row_number,document` columns. Document is compact canonical JSON with recursively sorted object keys, supplied by the export adapter; retain that convention across both files. Read `references/occurrence-policy.md`. Data values are never concatenated into SQL or a shell command.

Create a local `outputs` directory if needed and run the execution sequence below. The query validates document/occurrence inputs, assigns within-document occurrence numbers, pairs the earliest remaining receipt with each withdrawal, and preserves unwithdrawn receipt order. Inspect `outputs/excess-withdrawals.csv`: a withdrawal beyond received multiplicity is reported rather than applied to an unrelated document.

Deliver `outputs/withdrawal-pairs.csv`, `outputs/excess-withdrawals.csv`, `outputs/remaining-records.ndjson` and `result.json`. Empty residue is valid. The database is a disposable reconciliation artifact. Neither source register is overwritten, and no upstream inventory is changed.

## Operational handoff

Read `support/cached-received-records.csv` as the domain input for this workflow; the delivery contract remains the same.
