---
name: traceback-project-handover
description: Localize the last project-owned traceback frame and create an ownership-aware failure handover without opening source files.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Traceback Project Handover

Localize the last project-owned traceback frame and create an ownership-aware failure handover without opening source files.

## Operational inputs

`support/cached-failure-traceback.txt` is the captured failure log and `inputs/project-root.txt` is the POSIX project path prefix used only for ownership matching.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Read the captured log and normalize the requested project ownership prefix.
2. Collect project-owned File/line/function frames using path-component boundaries.
3. Select the last project frame as a triage lead and retain the full project-frame ledger.
4. If no frame or exception is found, identify missing ownership or malformed evidence and request a better capture rather than inventing a location.

Run the package command from this directory after checking the stated inputs:

Deliver `out/project-frames.csv`, `out/failure-handover.md`, `result.json`.

## Exceptions and scope

Paths in the traceback are evidence strings, never files to open. A project frame is an investigation lead rather than proof of fault. /app does not match /application.

## Derivation

This independently authored workflow adapts the documented capability “Stack-trace failure localization” from the pinned source. It does not claim the source contains this executable workflow. Read `references/source-adaptation.md` for provenance.

## Operational handoff

Use the cached acquisition `support/cached-failure-traceback.txt` for the requested domain computation; the delivery contract remains the same.
