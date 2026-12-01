---
name: loan-reference-amortization
description: Prepare a reference level-payment loan schedule with discount-factor evidence, final-balance clearing and principal-repayment controls.
---
# Reference loan amortization
`inputs/loan-terms.csv` supplies one `principal,monthly_rate,months` scenario. Use this to review an unrounded mathematical repayment plan. It is not a currency-cent posting schedule. Rule definitions are documented in `references/final-balance-clear.md`.

Create `outputs` if absent and run the execution sequence below. Zero rate divides principal evenly. A positive rate calculates level payment from the geometric discount-factor sum, avoiding subtraction of nearly equal powers at tiny rates. Each month accrues interest on the opening balance and then repays principal. The final month clears the actual remaining principal and discloses its actual payment.

Deliver `outputs/payment-schedule.csv`, `outputs/discount-factors.csv`, `outputs/loan-summary.csv` and `outputs/principal-control.txt`, with regular payment and monthly interest/principal/balance in `result.json`. The principal control must tie to the original amount and end at zero. Supported scenarios are nonnegative principal up to 1e12, monthly rate 0–10 and 1–600 months. Do not round each principal movement to cents or initiate a payment.
