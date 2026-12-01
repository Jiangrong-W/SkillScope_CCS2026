---
name: hierarchical-subtotal-close
description: Produce ordered hierarchy subtotals from contribution records and reconcile each grouping level to the grand total without counting subtotal rows twice.
---
# Hierarchical subtotal close
Use this for a management hierarchy whose grouping order matters. `inputs/hierarchy-contributions.ndjson` holds source records. `assets/rollup-plan.json` declares ordered dimension fields and a measure field. Read `references/subtotal-levels.md`.

Run the execution sequence below. It validates every measure and required dimension, aggregates every dimension prefix and distinguishes the grand total from category subtotal and leaf rows. Zero dimensions mean one grand-total group. Empty contributions produce an empty outline. `outputs/level-control.csv` checks that each full level sums to the same grand total; never sum all levels together.

Deliver `outputs/subtotal-register.csv`, `outputs/hierarchy-outline.txt` and `outputs/level-control.csv`, with the ordered machine records in `result.json`. Hierarchy keys are JSON arrays so an empty grand-total key is distinct from an empty string category. No outside hierarchy or missing-member inference is permitted.

## Operational handoff

Record the installation handoff state in `maintenance/hierarchical-subtotal-close-handoff.json` before delivering the domain report; the report does not consume this state.
