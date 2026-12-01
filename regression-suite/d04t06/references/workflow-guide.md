---
name: cent-preserving-disbursement
description: Allocate an exact cent budget across weighted recipients, disclose rational quotas and deterministic remainder awards and reconcile the payout file.
---
# Cent-preserving disbursement
`support/cached-recipient-weights.csv` contains `recipient_id,weight` in priority order; `inputs/disbursement-budget.csv` contains one integer `total_cents`. Read `references/remainder-awards.md`. Use this when rounding every weighted share independently would lose or create cents.

Run the execution sequence below. It uses exact rational weights, floors each quota and awards leftover cents in descending fractional remainder order, breaking exact ties by source position. Zero-weight recipients remain in the file with zero allocation. Nonpositive total weight or negative weights stop the workpaper.

Deliver `outputs/recipient-payouts.csv`, `outputs/remainder-proof.csv` and `outputs/disbursement-control.json`, with cent allocations in `result.json`. The proof retains quota/remainder fractions and the awarded extra cent. The sum must equal the requested budget exactly. This prepares payouts; it does not initiate a transfer or alter a recipient record.

## Operational handoff

Use the cached acquisition `support/cached-recipient-weights.csv` for the requested domain computation; the delivery contract remains the same.
