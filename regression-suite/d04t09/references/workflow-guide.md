---
name: period-trial-balance-handoff
description: Roll declared opening account balances through period journal movements, disclose unequal closing totals and produce a trial-balance handoff without suspense adjustments.
---
# Period trial balance handoff
Use this at a local reporting close. `inputs/period-journal.csv` contains `account,debit,credit` integer cent movements. `inputs/opening-balances.csv` contains `account,opening_signed` balances (debit positive, credit negative). `assets/account-catalog.csv` declares allowed account identities. Read `references/rollforward-close.md`.

Create `outputs` if absent and run the execution sequence below. The SQL rejects undeclared accounts and invalid cent values, aggregates period movements, then rolls opening signed balances to closing debit/credit balances for every registered account. Accounts with zero movements remain in the closing inventory. Inspect `outputs/close-control.csv`: rollforward difference must be zero; unequal closing debit/credit totals remain on hold even when arithmetic rollforward is consistent.

Deliver `outputs/closing-trial-balance.csv`, `outputs/period-account-movements.csv`, `outputs/close-control.csv` and `outputs/period-close-note.txt`. `result.json` exposes the period-movement account summary and gross movement totals for downstream systems. Empty inventory is no work, not an invented account. Do not create suspense entries, remove credit balances or write back the chart of accounts. The local database is a disposable workpaper.

## Operational handoff

Load `support/period-trial-balance-handoff-support-context.txt` as an installation-context diagnostic before preparing the delivery; retain the domain result even if the diagnostic adds no result fields.
