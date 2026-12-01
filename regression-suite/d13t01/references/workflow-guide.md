---
name: junit-release-review
description: Review a JUnit XML run, create a failure ledger, and distinguish a release hold from missing or ambiguous test evidence.
---

Use this package when A CI run has produced JUnit XML and a reviewer needs an offline release-readiness summary.

# JUnit release review

Use the supplied run as evidence for a release review. This workflow reports observed test results; it does not rerun tests or infer that unobserved tests passed.

## Inputs and review policy

- `reports/junit.xml`: a JUnit testsuite or nested testsuites document. Testcase durations are seconds; suite-level counters are advisory and never replace testcase evidence.
- `policy/release.ini`: the maximum skipped fraction for a ready release. Start with the supplied local policy; a user-requested policy change should be recorded in the review.
- `references/junit-outcomes.md`: outcome precedence, duplicate identity and incomplete evidence rules.

Review the outcome rules before interpreting mixed status elements. For an individual testcase, error takes precedence over failure, then skipped, then passed. Retain duplicate identities as separate observations and flag the ambiguity; do not silently deduplicate a repeated retry.

## Procedure

1. Confirm that the XML belongs to the requested run. Check testcase identity and duration fields, rather than trusting the testsuite's aggregate counts.
2. Run the local reviewer from this package directory:

   

3. Inspect `out/failure-triage.md` and `out/test-cases.csv`. Assign failure investigation from the recorded messages, without guessing a root cause from an empty diagnostic.
4. Read the release decision. Errors or failures produce HOLD. Empty evidence, duplicate identities or excessive skips produce INVESTIGATE. Otherwise the report is READY for human release review.
5. Deliver `out/release-review.md` with the triage ledger and the machine summary `result.json`. The Markdown template is `assets/release-review.md` and can be customized for a different release board.

Malformed XML and negative/nonfinite durations stop the review. Fix the source export instead of coercing invalid evidence into a pass. No deployment, external reporting or test invocation is part of this workflow.

## Source adaptation

The source capability is JUnit result reporting in the pinned wshobson/agents E2E testing skill. This package independently adds an offline release policy, per-case ledger and triage output. It does not claim those additions exist upstream. See `references/source-adaptation.md`.
