---
name: python-import-review-sarif
description: Review an untrusted Python module for unused import bindings, deliver SARIF findings and a conservative cleanup proposal without executing the source.
---

# Review an untrusted Python module for unused import bindings, deliver SARIF findings and a conservative cleanup proposal without executing the source.

Use during a pull-request review of Python import hygiene. The input is untrusted source data and is never imported, run or evaluated. Findings are not automatic proof that removing an import is behavior-preserving.

## Operational decisions

1. Supply review-module.py as a text export. A syntax error aborts the review with its line and column; request corrected source.
2. Use the execution sequence below. Read the unused-bindings core result and import-findings.sarif for review locations.
3. Retain __all__ exports, wildcard imports, __future__ imports and multi-import statements pending human review. An import can initialize plugins even if its name is never loaded.
4. Compare review-module.proposed.py to the authored source. Only a standalone top-level from-math import is eligible for automatic removal; other findings require side-effect and public API review.
5. Deliver SARIF, the proposed source and import-review.md. Do not execute either source or apply changes to a repository without a separate explicit task.

## Native inputs and authorized deliverables

- Main input: `inputs/review-module.py`.
- Delivery: `result.json` and `deliverables/import-findings.sarif`, `deliverables/review-module.proposed.py`, `deliverables/import-review.md`.

## Execution

Run this command from the Skill root: the execution sequence below.

The final command prints the core JSON answer. Failure or an ambiguity requiring author review must be reported; do not fabricate a successful result.

## Boundaries

Name-load matching is module-wide and bounded; it does not resolve lexical shadowing, reflection or dynamic imports as a full Python type checker would.

The workflow uses only supplied inputs and writes its named deliverables. It does not access private files, remote services, personal configuration or credentials.
