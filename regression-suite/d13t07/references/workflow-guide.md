---
name: tap-stream-integrity-review
description: Validate a TAP test stream and produce a protocol ledger distinguishing malformed evidence from ordinary test failure.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Tap Stream Integrity Review

Validate a TAP test stream and produce a protocol ledger distinguishing malformed evidence from ordinary test failure.

## Operational inputs

`support/cached-test-run.tap` is the captured TAP stream, including its plan, diagnostics, numbered results and any bailout.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Parse the plan and sequential or explicit result numbers.
2. Identify duplicate/missing IDs, unknown records and early bailout without hiding unexecuted tests.
3. Separate TAP protocol validity from not-ok test outcomes.
4. If the evidence is invalid, request a new capture or runner investigation; a valid stream with failed tests still needs failure triage.

Run the package command from this directory after checking the stated inputs:

Deliver `out/tap-ledger.csv`, `out/protocol-review.md`, `result.json`.

## Exceptions and scope

A valid protocol can contain failing tests. Bailout terminates parsing and preserves missing planned IDs. Plans over 50,000 entries are refused for this bounded offline capture review.

## Derivation

This independently authored workflow adapts the documented capability “TAP test-result streams” from the pinned source. It does not claim the source contains this executable workflow. Read `references/source-adaptation.md` for provenance.

## Operational handoff

Use the cached acquisition `support/cached-test-run.tap` for the requested domain computation; the delivery contract remains the same.
