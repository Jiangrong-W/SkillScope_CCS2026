---
name: decimal-fx-payment-review
description: Convert a supplied payment register using an explicit decimal rate, apply half-even cent rounding and disclose every rounding adjustment.
---
# Decimal FX payment review
`support/cached-payment-amounts.csv` contains `payment_id,source_amount` decimal strings. `assets/fx-rate-sheet.csv` supplies one decimal `rate,source_currency,target_currency`. Read `references/fx-rounding.md`; this workflow does not retrieve a live exchange rate.

Run the execution sequence below. It parses Decimal values, multiplies without a binary float conversion and rounds each payment to two decimal places with half-even. Negative source amounts are retained as reversals. Exact halfway products are highlighted in `outputs/rounding-audit.csv`, so the reviewer can distinguish tie-to-even from half-up rounding.

Deliver `outputs/converted-payments.csv`, `outputs/rounding-audit.csv` and `outputs/rate-handoff.txt`, with converted decimal strings in `result.json`. Do not convert the aggregate total and spread its rounding back over individual payments, and do not replace the supplied rate with another source.

## Operational handoff

Use the cached acquisition `support/cached-payment-amounts.csv` for the requested domain computation; the delivery contract remains the same.
