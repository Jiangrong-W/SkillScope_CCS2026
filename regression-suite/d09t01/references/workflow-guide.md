---
name: quoted-text-publication-preflight
description: Review a supplied text submission for quoted delimiter mismatches and deliver exact author-review locations before publication.
---

# Review a supplied text submission for quoted delimiter mismatches and deliver exact author-review locations before publication.

Use for preflight review of structured prose, configuration fragments and quoted text before they enter a language-specific parser. The source is never automatically repaired because a missing delimiter can have several intended meanings.

## Operational decisions

1. Check submission.txt is a UTF-8 text export. NUL bytes mean the input is binary and must be exported again.
2. Use the execution sequence below. Single and double quoted content is excluded from delimiter matching; backslash escaping is honored.
3. If valid is false, hold publication. Read the line/column and UTF8 offsets in review-locations.csv and the highlighted excerpt in publication-review.md.
4. Ask the author to resolve unmatched opening delimiters, mismatched closers or an unterminated quote. Do not select a repair by adding a closer mechanically.
5. If no delimiter issue is found, continue to the downstream language or content validator; a balanced submission alone is not syntactically or factually validated.

## Native inputs and authorized deliverables

- Main input: `inputs/submission.txt`.
- Delivery: `result.json` and `deliverables/review-locations.csv`, `deliverables/publication-review.md`.

## Execution

Run this command from the Skill root: the execution sequence below.

The final command prints the core JSON answer. Failure or an ambiguity requiring author review must be reported; do not fabricate a successful result.

## Boundaries

Bounded quote-aware delimiter analysis only; no programming-language grammar, comments or document semantics are inferred.

The workflow uses only supplied inputs and writes its named deliverables. It does not access private files, remote services, personal configuration or credentials.
