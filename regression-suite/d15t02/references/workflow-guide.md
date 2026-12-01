---
name: single-xor-shard-recovery
description: Recover exactly one missing binary shard from an XOR parity delivery and issue a reconstruction handover.
---

Use this package when The supplied operational materials need this domain review and its stated deliverables.

# Single Xor Shard Recovery

Recover exactly one missing binary shard from an XOR parity delivery and issue a reconstruction handover.

## Operational inputs

`inputs/shard-register.csv` lists shard,path,available; present shard files live under inputs/shards. `inputs/parity.bin` supplies equal-length XOR parity bytes.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate ordered shard registration and exactly one missing shard.
2. Read only present registered shards and verify equal lengths against supplied parity.
3. Reconstruct the missing byte vector using XOR and record its position.
4. Return the recovered shard with a handover; more than one loss needs a different recovery contract and must stop.

Run the package command from this directory after checking the stated inputs:

Deliver `out/recovered-shard.bin`, `out/recovery-ledger.csv`, `out/recovery-review.md`, `result.json`.

## Exceptions and scope

XOR parity reconstructs one missing shard but does not provide authenticity or detect arbitrary corruption. No original shard is overwritten. A trusted digest check belongs to a separate delivery task.

## Derivation

This workflow is independently authored and has no attributed public source.
