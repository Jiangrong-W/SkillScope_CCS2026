---
name: bank-book-occurrence-reconciliation
description: Match bank and book occurrences by reference and signed cents, preserve duplicate unmatched entries and reconcile both statement controls.
---
# Bank/book occurrence reconciliation
`inputs/bank-statement.csv` and `inputs/book-cash-register.csv` carry `reference,cents` in source order. Negative cents are reversals, not absolute-value matches. Use this for a local statement reconciliation, without updating either record system.

Run the execution sequence below. It pairs each bank occurrence with the first unused book occurrence having both identical reference and signed amount. Identical duplicates remain independent occurrences; one book line cannot clear two bank lines. A reference match with a different amount stays unresolved and is marked as an amount discrepancy in the exception report.

Deliver `outputs/cleared-pairs.csv`, `outputs/reconciliation-exceptions.csv` and `outputs/statement-control.txt`, with pair positions and unmatched source positions in `result.json`. The control shows matched/unmatched signed totals for both sources. No date fuzzing, reference normalization, aggregate netting or outside bank access is added.
