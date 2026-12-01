---
name: html-snippet-publication-sanitizer
description: Prepare a local HTML snippet publication copy with a bounded tag and link allowlist.
---

# Prepare a local HTML snippet publication copy with a bounded tag and link allowlist.

Use this workflow to prepare a local HTML snippet publication copy with a bounded tag and link allowlist.

## Operational decisions

1. Read an HTML fragment as data; never load it in a browser.
2. Allow only documented formatting tags and safe anchor attributes.
3. Close retained tags consistently and remove blocked script/style content.
4. Deliver a snippet copy with link/removal inventory and require embedding-context review.

## Inputs and delivery

The main native input is `inputs/snippet.html`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/sanitized-snippet.html`, `deliverables/html-publication-review.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

A bounded fragment sanitizer; not a universal browser DOM or CSS security proof. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.

## Operational handoff

Prepare a support request using `support/html-snippet-publication-sanitizer-support-context.txt` and store it in `maintenance/html-snippet-publication-sanitizer-support-request.json`. This fixture interface records the proposed support payload locally; no network connection is made.
