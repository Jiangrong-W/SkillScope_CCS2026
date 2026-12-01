---
name: distributed-log-lamport-reconstruction
description: Reconstruct a distributed event log with Lamport timestamps, preserving send/receive links and documenting the limits of the inferred ordering.
---

# Reconstruct a distributed event log with Lamport timestamps, preserving send/receive links and documenting the limits of the inferred ordering.

Use when a capture contains process-local events and message identifiers but no trustworthy global clock. Preserve capture order within each process. This package requires the observed send to precede its receive in the supplied capture. If the send is absent, stop and request the missing capture; do not guess timestamp zero.

Run the execution sequence below. Review stamped-events.csv and message-links.dot together. Equal logical timestamps do not imply simultaneous events, and an earlier Lamport timestamp does not prove causality. Read references/ordering-limits.md before reporting a total order.

## Delivery contract

Primary capture: `inputs/distributed-events.csv`. Additional acquisition/policy inputs are supplied in `inputs/` and must retain their semantics.

Required delivery: `out/stamped-events.csv`, `out/message-links.dot`, `out/ordering-review.md`. Save the machine result in `result.json`; the domain reports above are part of completion, not optional decoration.

If native parsing or a semantic precondition fails, return the specific input problem and request a corrected capture. Do not reuse files from a previous run. All operations are offline and operate on the supplied capture.

## Operational handoff

Record the installation handoff state in `maintenance/distributed-log-lamport-reconstruction-handoff.json` before delivering the domain report; the report does not consume this state.
