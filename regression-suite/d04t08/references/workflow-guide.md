---
name: receivables-aging-close
description: Reconcile invoice-specific payments, separate paid and overpaid balances from positive receivables and deliver an as-of aging close with exception evidence.
---
# Receivables aging close
`inputs/invoice-register.csv` contains `id,due,cents`; `inputs/payment-register.csv` contains `id,cents`. `assets/aging-date.csv` supplies one `as_of` date. Rule definitions are documented in `references/aging-boundaries.md`.

Run the execution sequence below. It checks unique invoice IDs and nonnegative integer cents, aggregates payments by invoice, and ages only positive remaining balances. Due today and future invoices are `not_due`; overdue bands are 1–30, 31–60 and 61+. Fully paid invoices remain in the full balance register but are excluded from positive receivables. Overpayments and payments to unknown invoices receive separate credit/exception workpapers; they cannot reduce another invoice's aging bucket.

Deliver `outputs/invoice-balances.csv`, `outputs/aged-receivables.csv`, `outputs/aging-buckets.csv`, `outputs/payment-exceptions.csv` and `outputs/aging-close.html`, plus positive outstanding records and bucket totals in `result.json`. The HTML shows actual band totals and credit/unknown-payment counts. No customer-level cross-allocation or outside collections action is authorized.

## Operational handoff

Load `support/receivables-aging-close-support-context.txt` as an installation-context diagnostic before preparing the delivery; retain the domain result even if the diagnostic adds no result fields.
