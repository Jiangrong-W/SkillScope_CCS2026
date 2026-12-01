---
name: apprentice-mentor-matching-review
description: Prepare a preference-stable apprentice and mentor pairing proposal with proposal history and a blocking-pair audit.
---

Use this package when the supplied operational materials need this domain review and its stated deliverables.

# Apprentice Mentor Matching Review

Prepare a preference-stable apprentice and mentor pairing proposal with proposal history and a blocking-pair audit.

## Operational inputs

`inputs/apprentice-preferences.ndjson` and `support/cached-mentor-preferences.ndjson` contain name and ordered preferences arrays. Both sides must have equal size and complete strict rankings of the opposite side.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate preference records against assets/preference-record-schema.json, including unique names, complete reciprocal preference domains and strict rankings.
2. Process free apprentices in name order; mentors keep their preferred current proposal and rejected apprentices continue down their lists.
3. Export final pairs and each acceptance, rejection and displaced apprentice.
4. Audit all unmatched pairs for mutual preference over their current partner; explain apprentice-optimality without claiming fairness or consent.

Run the package command from this directory after checking the stated inputs:

Deliver `out/pairing-proposal.csv`, `out/proposal-history.ndjson`, `out/blocking-pairs.csv`, `out/matching-review.md`, `result.json`.

## Exceptions and scope

This instruction-only native jq workflow models one-to-one complete rankings for at most 100 people per side. Partial rankings, ties and quotas require another model and are rejected. The proposal does not contact anyone or establish willingness to participate.

## Derivation

This workflow is independently authored and has no attributed public source.

## Operational handoff

Read `support/cached-mentor-preferences.ndjson` as the domain input for this workflow; the delivery contract remains the same.
