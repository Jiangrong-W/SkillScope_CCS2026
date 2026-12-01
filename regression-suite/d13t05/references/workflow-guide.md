---
name: mutation-survivor-review
description: Audit a mutation-testing ledger and produce a survivor backlog with explicit equivalent and invalid exclusions.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Mutation Survivor Review

Audit a mutation-testing ledger and produce a survivor backlog with explicit equivalent and invalid exclusions.

## Operational inputs

`inputs/mutants.csv` has id,status,equivalent; status is killed/survived/invalid and equivalent is true/false. Equivalent classification must come from reviewed evidence, not the desired score.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate unique mutant IDs and reviewed equivalence flags.
2. Exclude equivalent and invalid mutants from the denominator with recorded reasons.
3. Compute the observed killed fraction and prepare surviving eligible mutants for test design.
4. When no eligible mutants remain, report insufficient evidence instead of a perfect mutation score.

Run the package command from this directory after checking the stated inputs:

Deliver `out/mutation-ledger.csv`, `out/survivor-backlog.csv`, `out/mutation-review.md`, `result.json`.

## Exceptions and scope

An equivalent flag is an input assertion needing reviewer evidence. Unknown statuses, duplicate IDs and invalid flags stop the audit. No mutation runner or source changes are executed.

## Derivation

This workflow is independently authored and has no attributed public source.
