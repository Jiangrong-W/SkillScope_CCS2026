---
name: group-sensitive-diversity-review
description: Audit distinct sensitive-value diversity within supplied quasi-identifier groups and deliver a release-review ledger.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Group Sensitive Diversity Review

Audit distinct sensitive-value diversity within supplied quasi-identifier groups and deliver a release-review ledger.

## Operational inputs

`inputs/grouped-records.csv` contains quasi,sensitive observations; `inputs/diversity-level.txt` supplies the positive required distinct-value count.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate group identifiers and the positive diversity threshold.
2. Count distinct sensitive values rather than repeated observations within each group.
3. Flag groups below the threshold and preserve observation counts for evidence interpretation.
4. Hold violating groups for release review; an empty dataset is explicitly no population, not evidence of privacy protection.

Run the package command from this directory after checking the stated inputs:

Deliver `out/group-diversity.csv`, `out/release-diversity-review.md`, `result.json`.

## Exceptions and scope

This is distinct-value l-diversity on the supplied groups only. It does not assess semantic similarity, entropy, skewness, background knowledge or consent. No new sensitive values are invented to satisfy a group.

## Derivation

This workflow is independently authored and has no attributed public source.
