---
name: regression-bisect-session-review
description: Review a regression bisect session and prepare the next test request without checking out commits.
---

# Review a regression bisect session and prepare the next test request without checking out commits.

Use this workflow to review a regression bisect session and prepare the next test request without checking out commits.

## Operational decisions

1. Load an ordered history and good/bad/skip observations.
2. Reject duplicate history IDs and contradictory good/bad labels.
3. Narrow the interval and choose the nearest eligible midpoint deterministically.
4. Produce a test request or blocked/boundary decision without running checkout or tests.

## Inputs and delivery

The main native input is `support/cached-bisect-session.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/next-test-request.json`, `deliverables/bisect-register.csv` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Requires a supplied monotonic ordered history; does not verify ancestry or actual regression behavior. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Use the cached acquisition `support/cached-bisect-session.json` for the requested domain computation; the delivery contract remains the same.
