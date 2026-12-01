---
name: branch-outcome-test-gap-review
description: Review declared branch outcomes against observed test traces and prepare a targeted missing-outcome test backlog.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Branch Outcome Test Gap Review

Review declared branch outcomes against observed test traces and prepare a targeted missing-outcome test backlog.

## Operational inputs

`inputs/branch-catalog.txt` lists required branch IDs; `inputs/branch-outcomes.csv` records branch,outcome where outcome is true or false. Unknown observed branches are evidence mismatches, not additional covered requirements.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate the declared branch catalog and boolean trace records.
2. Count each required false/true outcome once; separate observations outside the catalog.
3. Convert missing outcomes into a test backlog with expected branch direction.
4. If there are no branches, report no requirements rather than claiming full coverage; otherwise prioritize uncovered outcomes.

Run the package command from this directory after checking the stated inputs:

Deliver `out/missing-outcomes.csv`, `out/unmapped-observations.csv`, `out/coverage-review.md`, `result.json`.

## Exceptions and scope

Duplicate catalog entries are collapsed with a review warning. Invalid boolean tokens stop analysis. The review assesses declared outcomes only and does not establish path coverage or test quality.

## Derivation

This workflow is independently authored and has no attributed public source.
