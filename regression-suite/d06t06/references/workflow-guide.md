---
name: compiler-depfile-import-review
description: Import a compiler dependency file into a build input register and identify malformed or empty target rules.
---

# Import a compiler dependency file into a build input register and identify malformed or empty target rules.

Use this workflow to import a compiler dependency file into a build input register and identify malformed or empty target rules.

## Operational decisions

1. Read an actual compiler .d dependency file as data.
2. Join backslash-newline continuations and scan the first unescaped colon.
3. Tokenize escaped filename spaces/colons without passing filenames to a shell.
4. Deliver a deduplicated prerequisite register and empty/malformed target review evidence before build import.

## Inputs and delivery

The main native input is `support/cached-compile.d`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/build-prerequisites.txt`, `deliverables/depfile-import-review.json`, `deliverables/dependency-rule-register.csv`, `deliverables/depfile-line-issues.json`, `deliverables/workflow-data.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Bounded Make depfile syntax, not general Make evaluation; comments/variables/functions and Windows drive-letter ambiguity require manual review. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Read `support/cached-compile.d` as the domain input for this workflow; the delivery contract remains the same.
