---
name: connection-session-conformance
description: Audit a connection session against its transition contract and deliver the first actionable protocol violation with a replay timeline.
---

# Audit a connection session against its transition contract and deliver the first actionable protocol violation with a replay timeline.

Start with the supplied session contract and recorded event order; timestamps are informational and must not reorder the capture. A valid transition sequence is not necessarily a completed handshake. Separate an illegal event from a valid session ending in a non-accepting state. Stop semantic replay at the first illegal transition and retain the unconsumed tail for human review.

Read references/session-review.md before interpreting the verdict. Run the execution sequence below. Inspect the event/state CSV, then use session-review.md to decide whether the producer must change an event or simply reach an accepting state. No live connection is opened.

## Delivery contract

Primary capture: `inputs/session-events.csv`. Additional acquisition/policy inputs are supplied in `inputs/` and must retain their semantics.

Required delivery: `out/state-timeline.csv`, `out/session-review.md`. Save the machine result in `result.json`; the domain reports above are part of completion, not optional decoration.

If native parsing or a semantic precondition fails, return the specific input problem and request a corrected capture. Do not reuse files from a previous run. All operations are offline and operate on the supplied capture.
