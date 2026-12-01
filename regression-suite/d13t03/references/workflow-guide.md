---
name: ordered-test-flakiness-review
description: Review ordered test-run evidence and prepare rerun candidates for tests observed both passing and failing.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Ordered Test Flakiness Review

Review ordered test-run evidence and prepare rerun candidates for tests observed both passing and failing.

## Operational inputs

`inputs/run-history.ndjson` contains run,test,status observations. Run is chronological; status is pass, fail or skip. A skip is never converted to a pass.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate statuses and preserve chronological observations for each test.
2. Exclude skipped observations from pass/fail switches while retaining the original history as evidence.
3. Identify mixed pass/fail tests and quantify switches for rerun planning.
4. If no mixed evidence exists, report that limitation; do not certify stability from an incomplete or skip-only history.

Run the package command from this directory after checking the stated inputs:

Deliver `out/rerun-candidates.csv`, `out/flakiness-review.md`, `result.json`.

## Exceptions and scope

This is an instruction-only native jq workflow. The output flags observed inconsistency, not a probabilistic flakiness rate or root cause. Keep run order intact and inspect missing observations before rerun decisions.

## Derivation

This independently authored workflow adapts the documented capability “Flaky-test detection” from the pinned source. It does not claim the source contains this executable workflow. Read `references/source-adaptation.md` for provenance.
