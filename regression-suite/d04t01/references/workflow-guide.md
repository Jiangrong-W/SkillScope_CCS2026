---
name: journal-balance-release-review
description: Review each posted journal for debit/credit equality, retain account-line evidence and issue a release-or-hold register without inventing balancing entries.
---
# Journal balance release review
`inputs/journal-lines.csv` contains `journal_id,account,debit_cents,credit_cents`. A journal may have multiple account lines; the check is per journal, not merely a grand-total net that could conceal offsetting errors. Read `references/balance-release.md`.

Run the execution sequence below. It validates nonnegative integer cent amounts and nonempty journal/account identities, totals each journal and attaches its source lines. Balanced journals receive `ready_for_review`; unequal journals remain on hold with their signed difference. An empty ledger is explicitly no work. This review does not claim that balanced journals have correct account selection.

Deliver `outputs/journal-release-register.csv`, `outputs/held-journal-lines.csv` and `outputs/journal-review.txt`, plus balanced IDs and differences in `result.json`. Do not add a suspense line or net one journal's debit excess against another journal's credit excess. Original source line numbers remain in the held-journal evidence.
