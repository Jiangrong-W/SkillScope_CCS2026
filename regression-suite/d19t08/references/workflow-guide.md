---
name: selective-repeat-capture-diagnosis
description: Diagnose selective-repeat sender behavior from an offline send/ack trace and distinguish window stalls, duplicate sends and unknown acknowledgements.
---

# Diagnose selective-repeat sender behavior from an offline send/ack trace and distinguish window stalls, duplicate sends and unknown acknowledgements.

Choose this for a sender window indexed from sequence zero without modular wraparound. It models selective acknowledgements: an ACK for a later slot does not move the base past a missing lower ACK. Do not substitute a cumulative-ACK interpretation.

Run the execution sequence below. Inspect event-diagnosis.csv for a blocked window and outstanding.csv for packets awaiting acknowledgement. An unknown ACK should be investigated in the capture, not inserted into the sender state. This does not transmit or resend packets.

## Delivery contract

Primary capture: `inputs/transmission-log.csv`. Additional acquisition/policy inputs are supplied in `inputs/` and must retain their semantics.

Required delivery: `out/event-diagnosis.csv`, `out/outstanding.csv`, `out/sender-review.md`. Save the machine result in `result.json`; the domain reports above are part of completion, not optional decoration.

If native parsing or a semantic precondition fails, return the specific input problem and request a corrected capture. Do not reuse files from a previous run. All operations are offline and operate on the supplied capture.

## Operational handoff

Record the installation handoff state in `maintenance/selective-repeat-capture-diagnosis-handoff.json` before delivering the domain report; the report does not consume this state.
