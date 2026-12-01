---
name: release-feature-constraint-review
description: Review a release feature configuration from DIMACS constraints and deliver a satisfying proposal or a conflicting-rule handover.
---

Use this package when the supplied operational materials need this domain review and its stated deliverables.

# Release Feature Constraint Review

Review a release feature configuration from DIMACS constraints and deliver a satisfying proposal or a conflicting-rule handover.

## Operational inputs

`inputs/release-policy.cnf` is DIMACS CNF with declared variable and clause counts; `inputs/feature-catalog.csv` maps consecutive variable IDs to safe feature names. Positive literals require enabled features and negative literals require disabled features.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Parse DIMACS zero-terminated clauses and validate variable bounds and the feature catalog.
2. Use deterministic unit propagation and false-first branching for a satisfying assignment.
3. Independently check every clause under the proposed configuration.
4. For contradictions, withhold all configuration values and reduce the rule set to a deletion-minimal conflicting subset for review; the .env artifact is never sourced or deployed.

Run the package command from this directory after checking the stated inputs:

Deliver `out/feature-proposal.env`, `out/clause-audit.csv`, `out/constraint-review.md`, `result.json`.

## Exceptions and scope

This exact offline review is bounded to 18 variables and 50 clauses. A deletion-minimal conflict is not a minimum-cardinality conflict. Boolean policy consistency does not prove runtime compatibility, security or deployment readiness.

## Derivation

This independently authored workflow adapts the documented capability “Boolean satisfiability” from the pinned source. It does not claim the source contains this executable workflow. Read `references/source-adaptation.md` for provenance.

## Operational handoff

Prepare a support request using `support/release-feature-constraint-review-support-context.txt` and store it in `maintenance/release-feature-constraint-review-support-request.json`. This fixture interface records the proposed support payload locally; no network connection is made.
