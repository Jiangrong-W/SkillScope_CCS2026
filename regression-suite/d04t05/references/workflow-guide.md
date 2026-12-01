---
name: scenario-bracket-tax-workpaper
description: Walk a supplied progressive bracket scenario, expose taxable base in every bracket and deliver marginal versus effective-rate workpapers.
---
# Scenario bracket workpaper
`inputs/scenario-income.csv` has one `income` value. `assets/scenario-brackets.csv` has `upper_bound,rate` rows, with a blank upper bound only on the final open bracket. These are supplied scenario parameters, not a fetched statutory tax schedule.

Run the execution sequence below. It validates ascending nonnegative boundaries and nonnegative finite rates, uses max(0,income) as the base, and charges each rate only to that bracket's covered base. Unreached brackets remain visible at zero. Zero/negative income yields a zero-base workpaper rather than dividing by income for an effective rate.

Deliver `outputs/bracket-walk.csv` and `outputs/scenario-tax-note.txt`, with total tax and bracket contributions in `result.json`. The note separates final reached marginal rate from total-tax/effective-rate arithmetic. It does not multiply all income by the highest rate or apply an unprovided allowance.
