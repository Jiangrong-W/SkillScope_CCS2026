---
name: command-launch-contract-review
description: Review a proposed launcher command as data and report argv without executing it.
---

# Review a proposed launcher command as data and report argv without executing it.

Use this workflow to review a proposed launcher command as data and report argv without executing it.

## Operational decisions

1. Read command text without passing it to any shell.
2. Tokenize POSIX quoting and reject an unbalanced quote.
3. Flag an empty executable, NUL and standalone shell operators.
4. Deliver indexed argv and a launcher contract for manual executable approval.

## Inputs and delivery

The main native input is `inputs/launcher-command.txt`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/launcher-contract.json`, `deliverables/argv-review.csv` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

POSIX shlex tokenization is not shell expansion or a full command security analysis. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
