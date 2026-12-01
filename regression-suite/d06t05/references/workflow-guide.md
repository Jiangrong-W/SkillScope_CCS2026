---
name: source-bound-build-cache-manifest
description: Prepare source-bound build cache keys and identify identical reusable target signatures without accessing a cache service.
---

# Prepare source-bound build cache keys and identify identical reusable target signatures without accessing a cache service.

Use this workflow to prepare source-bound build cache keys and identify identical reusable target signatures without accessing a cache service.

## Operational decisions

1. Read a native build manifest and safe referenced source files, rather than trusting embedded source fingerprints.
2. Hash canonical source/flag/dependency-key objects recursively and reject cycles.
3. Attach actual source hashes and dependency hashes to the cache manifest.
4. Group identical signatures for review without uploading or trusting a remote cache.

## Inputs and delivery

The main native input is `inputs/build-manifest.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/cache-upload-manifest.json`, `deliverables/reuse-review.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Only declared source, flags and dependency order; compiler/environment/platform identity must be added before production cache sharing. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
