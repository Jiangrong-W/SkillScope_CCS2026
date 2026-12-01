---
name: local-document-search-index
description: Build a reproducible local search index and term review report from a document collection.
---

# Build a reproducible local search index and term review report from a document collection.

Use this workflow to build a reproducible local search index and term review report from a document collection.

## Operational decisions

1. Read a document catalog and enforce unique IDs and paths under its input collection.
2. Index lowercase ASCII alphanumeric terms with original character starts.
3. Compute document frequency and occurrence counts for search tuning.
4. Deliver a term index, vocabulary CSV and document coverage register without uploading content.

## Inputs and delivery

The main native input is `inputs/document-catalog.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/search-vocabulary.csv`, `deliverables/document-search-register.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

ASCII tokenization only; not linguistic stemming or semantic search. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
