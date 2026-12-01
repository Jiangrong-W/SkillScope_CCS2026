---
name: category-cross-tab
description: Create a category cross-tab from contribution lines, distinguish absent cells from observed zeroes and reconcile the table to its source total.
---
# Category contribution cross-tab
`inputs/contributions.csv` is a contribution register with `group,category,value`. Values may be negative reversals. Use this when a spreadsheet pivot must remain traceable to its source lines.

Run the execution sequence below. It rejects non-finite amounts, accumulates repeated group/category cells and builds a lexical row/column grid. An absent cell is displayed as zero but marked `no_source_lines`; a zero produced by offsetting lines is marked `observed_zero`. Inspect `outputs/cell-lineage.csv` before treating a zero as inactivity. Empty input produces header-only tables and an explicit no-data statement.

Deliver `outputs/cross-tab.csv`, `outputs/cell-lineage.csv` and `outputs/table-control.txt`. The control reconciles grid totals to source contributions and lists reversal lines. `result.json` carries groups, categories and the matrix. Do not discard negative reversals or infer missing categories from an outside master list.
