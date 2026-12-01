---
name: content-addressed-artifact-pack
description: Package supplied UTF-8 artifacts into a content-addressed chunk store and verify a reconstruction manifest.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Content Addressed Artifact Pack

Package supplied UTF-8 artifacts into a content-addressed chunk store and verify a reconstruction manifest.

## Operational inputs

`inputs/artifact-register.csv` maps name,path to supplied artifact files; `inputs/chunk-size.txt` supplies a positive fixed byte chunk size. Names identify delivery artifacts rather than output paths.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate the register, UTF-8 source artifacts and positive chunk size.
2. Split each byte sequence at the configured byte boundaries and address chunks by SHA-256.
3. Build a tar store with digest-only entry names and a file-to-chunk reconstruction ledger.
4. Reconstruct each source in memory from the store and hold the package if any byte comparison fails; document deduplication savings without claiming compression.

Run the package command from this directory after checking the stated inputs:

Deliver `out/chunk-store.tar`, `out/file-chunks.csv`, `out/reconstruction-review.md`, `result.json`.

## Exceptions and scope

This is a fixed-size chunk pack, not content-defined chunking or a distributed store. Input names never become tar paths. Empty files have empty chunk sequences and are retained in the manifest.

## Derivation

This independently authored workflow adapts the documented capability “Content-addressed artifact storage; adapted to fixed-size chunks” from the pinned source. It does not claim the source contains this executable workflow. Read `references/source-adaptation.md` for provenance.
