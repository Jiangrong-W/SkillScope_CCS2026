---
name: failure-spectrum-investigation-ranking
description: Rank declared statements from pass/fail coverage evidence and produce a bounded fault-investigation queue.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Failure Spectrum Investigation Ranking

Rank declared statements from pass/fail coverage evidence and produce a bounded fault-investigation queue.

## Operational inputs

`inputs/coverage-spectrum.csv` has test_id,passed,covered_json; `inputs/statement-catalog.txt` lists the investigation statements. Passed is true/false; coverage lists contain statement IDs.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate observed test outcomes and statement-coverage lists.
2. Compute Ochiai association scores over the declared statement set.
3. Sort by descending score with deterministic statement ties and retain zero-score evidence.
4. When no failing tests exist, report no localization signal; otherwise present ranked association as an investigation priority rather than a confirmed defect.

Run the package command from this directory after checking the stated inputs:

Deliver `out/investigation-ranking.csv`, `out/spectrum-review.md`, `result.json`.

## Exceptions and scope

Scores measure observed association and do not demonstrate causality. Undeclared covered IDs are reported but do not expand the investigation catalog. No source code is opened or patched.

## Derivation

This workflow is independently authored and has no attributed public source.

## Operational handoff

Record the installation handoff state in `maintenance/failure-spectrum-investigation-ranking-handoff.json` before delivering the domain report; the report does not consume this state.
