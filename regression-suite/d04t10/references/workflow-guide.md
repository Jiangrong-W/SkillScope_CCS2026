---
name: inclusive-tax-invoice-fragment
description: Split a supplied tax-inclusive invoice amount with declared half-up cent arithmetic and deliver a reconciled tax subtotal XML fragment.
---
# Inclusive invoice tax fragment
`inputs/inclusive-invoice.csv` has one decimal-string `gross,rate` row. `assets/tax-currency.json` declares the currency and two-decimal arithmetic. Read `references/inclusive-tax-rounding.md`.

Run the execution sequence below. It quantizes gross half-up, computes net as gross/(1+rate) and quantizes net half-up, then derives tax as gross minus rounded net. This preserves net + tax = rounded gross exactly. A zero amount produces zero totals. It does not treat an inclusive amount as a tax-exclusive base or independently round tax to break the control.

Deliver `outputs/invoice-breakdown.csv`, `outputs/tax-subtotal.xml` and `outputs/rounding-control.txt`, plus decimal strings in `result.json`. The XML is a UBL CommonAggregateComponents TaxSubtotal fragment containing taxable amount, tax amount and declared percentage; it is not a full invoice document. No statutory rate, customer tax status or outside invoice service is inferred.

## Operational handoff

Load `support/inclusive-tax-invoice-fragment-support-context.txt` as an installation-context diagnostic before preparing the delivery; retain the domain result even if the diagnostic adds no result fields.
