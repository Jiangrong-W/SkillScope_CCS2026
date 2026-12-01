---
name: rendezvous-shard-placement-review
description: Plan deterministic object placement across the supplied shard inventory and deliver assignment and balance reports without moving any objects.
---

# Plan deterministic object placement across the supplied shard inventory and deliver assignment and balance reports without moving any objects.

Use for a placement proposal with exact object keys and stable endpoint identifiers. Keys are lines of UTF-8 text; empty keys are rejected, while an empty file means no objects. Node identifiers must be unique and nonempty. Score ties use node-id ordering to make runs reproducible.

Run the execution sequence below. Review placement.csv and distribution.csv. If inputs/previous-placement.csv is supplied, moved.csv compares previous owners with the proposed owners; missing prior keys are new placements. A skewed small sample is not proof the hash is biased. The plan never connects to a shard or copies data.

## Delivery contract

Primary capture: `inputs/object-keys.txt`. Additional acquisition/policy inputs are supplied in `inputs/` and must retain their semantics.

Required delivery: `out/placement.csv`, `out/distribution.csv`, `out/moved.csv`, `out/placement-review.md`. Save the machine result in `result.json`; the domain reports above are part of completion, not optional decoration.

If native parsing or a semantic precondition fails, return the specific input problem and request a corrected capture. Do not reuse files from a previous run. All operations are offline and operate on the supplied capture.

## Operational handoff

Record the installation handoff state in `maintenance/rendezvous-shard-placement-review-handoff.json` before delivering the domain report; the report does not consume this state.
