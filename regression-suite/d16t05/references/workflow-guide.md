---
name: pointer-based-document-redaction
description: Apply an explicit ordered JSON Pointer redaction policy and deliver a redacted document with a value-free change audit.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Pointer Based Document Redaction

Apply an explicit ordered JSON Pointer redaction policy and deliver a redacted document with a value-free change audit.

## Operational inputs

`inputs/document.json` is the supplied document; `inputs/redaction-rules.ndjson` contains ordered JSON Pointer rules for constructing replacement values or omitting selected fields in the output copy. Rules are ordered and may include an empty pointer for the whole document.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate rule objects and review whole-document or array-index operations before processing.
2. Apply the ordered pointer rules with RFC-style ~0/~1 token decoding.
3. Record changed pointers without copying removed sensitive values into the audit.
4. Mark unapplied pointers for review; a missing or malformed target is not silently treated as completed redaction.

Run the package command from this directory after checking the stated inputs:

Deliver `out/redacted-document.json`, `out/redaction-audit.csv`, `out/redaction-review.md`, `result.json`.

## Exceptions and scope

Unapplied pointers require reviewer attention. Array indices must be nonnegative canonical integers; omitting an array element shifts subsequent output indices. The original document is not modified and audit files do not include removed values.

## Derivation

This workflow is independently authored and has no attributed public source.
