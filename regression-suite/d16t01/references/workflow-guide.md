---
name: quasi-identifier-release-review
description: Review age and ZIP quasi-identifiers using SQLite, select the least coarse eligible k-anonymity generalization, and withhold unsafe releases.
---

Use this package when A local tabular release needs a documented equivalence-group audit before publishing a de-identified CSV.

# Quasi-identifier release review

Treat the provided age/ZIP table as the complete population for this local equivalence-group check. The result is a release candidate, not a claim of comprehensive anonymization or legal compliance.

## Materials

`inputs/records.csv` contains `row_id,age,zip` in source order. Ages are nonnegative integers and ZIP is text, so leading zeroes are preserved. `inputs/release-policy.csv` contains a single `k` row with a positive integer. Rule definitions are documented in `references/generalization-policy.md`.

The executable logic is native SQLite: `assets/schema.sql` validates imported fields; `assets/decision.sql` enumerates the generalization grid, tests every equivalence group, selects a candidate and writes the review artifacts. There is no Python program in this package.

## Procedure

1. Confirm the requested release population and k. Do not add unrelated records merely to inflate group sizes.
2. Run the following native command from the package directory. SQLite 3 with JSON functions is required.

   

3. Inspect all nine level combinations in `out/candidate-audit.csv`, rather than treating the selected level as unexplained output. Eligible combinations have no group smaller than k; rank by total level, then age level, then ZIP level.
4. If no combination is eligible, the decision is WITHHOLD and `out/released.csv` contains only headers. Keep the request unresolved; do not lower k silently. Empty populations produce an empty level-0 candidate and must still be identified as empty in the review.
5. Deliver `out/released.csv`, `out/release-review.md`, the candidate audit and `result.json`. Before an actual public release, assess sensitive attributes and background knowledge separately.

Invalid ages, missing ZIPs, duplicate row IDs and multiple policy rows cause a nonzero SQLite failure. Correct the source table before rerunning. The commands operate on an in-memory database and write only the stated deliverables.

## Adaptation scope

The pinned wshobson/agents source describes anonymization in a data-handling workflow. This package independently adds a finite age/ZIP k-anonymity grid and a CSV release audit. The source does not provide this SQL algorithm. See `references/source-adaptation.md`.
