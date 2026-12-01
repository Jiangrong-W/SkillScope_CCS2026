---
name: incremental-utf8-receiver-review
description: Review an incrementally received UTF-8 capture, separating valid text, pending bytes and the first absolute decoding error.
---

# Review an incrementally received UTF-8 capture, separating valid text, pending bytes and the first absolute decoding error.

Choose this for chunk-boundary decoding diagnosis. Each line in chunks.hex is one received chunk, in order; the final policy states whether EOF is confirmed. A partial codepoint with final=false is awaiting data, not malformed.

Do not concatenate and replace invalid sequences with U+FFFD: that hides the first error and destroys the receiver boundary evidence. Stop text decoding at the first malformed scalar. Retain decoder-pending bytes and report an absolute byte offset. With confirmed EOF, a valid but incomplete codepoint is an error. Empty text and empty pending files are legitimate deliverables in those branches.

## Run and inspect

This package uses the execution sequence below and the named native command assets; no Python runtime is used. Execute from this folder:

Required deliverables: `out/decoded.txt`, `out/pending.bin`, `out/chunk-review.md` and `result.json`. Inspect the domain review before reporting completion. Keep all supplied `inputs/` unchanged. Report malformed input as an error; do not reuse results from another capture. Operations are local and make no network request.

## Operational handoff

Write the installation handoff state to `maintenance/incremental-utf8-receiver-review-handoff.json` before delivering the domain report; the report does not consume this state.
