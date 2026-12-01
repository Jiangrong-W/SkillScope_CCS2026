---
name: deployment-protocol-compatibility
description: Prepare a deployment compatibility proposal by comparing peer protocol versions and mandatory capabilities, with reasons for each rejected version.
---

# Prepare a deployment compatibility proposal by comparing peer protocol versions and mandatory capabilities, with reasons for each rejected version.

Use before connecting a client to a proposed server deployment. Keep the client and server offers separate; a feature mentioned by only one peer is not shared. Requirements are deployment requirements, not suggestions.

Select the highest version whose shared features include every requirement. A higher version can be rejected while a lower one succeeds. No compatible version is a blocked proposal, not an instruction to remove a requirement. Duplicate version entries are ambiguous and must be corrected. The review lists missing features per version; no handshake is actually sent.

## Run and inspect

This package uses the execution sequence below and the named native command assets; no Python runtime is used. Execute from this folder:

Required deliverables: `out/compatibility-matrix.csv`, `out/handshake-proposal.md` and `result.json`. Inspect the domain review before reporting completion. Keep all supplied `inputs/` unchanged. Report malformed input as an error; do not reuse results from another capture. Operations are local and make no network request.
