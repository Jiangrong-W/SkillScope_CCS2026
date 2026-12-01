---
name: captured-packet-replay-window
description: Review which captured packet counters a bounded anti-replay window would admit and explain duplicates versus stale counters.
---

# Review which captured packet counters a bounded anti-replay window would admit and explain duplicates versus stale counters.

Use this during a captured-packet review, not as authentication of a live sender. The sequence counter is unsigned and the capture order is authoritative. Configure the replay window from receiver-policy.json; do not sort counters, as out-of-order delivery is the case being tested.

Run the execution sequence below. Distinguish duplicate counters inside the window from counters below the window edge. Report both as rejected, but describe them separately in packet-admissions.csv. A forward jump beyond the whole window resets the bitmap; it does not prove packet loss. Review packet-window.md before changing receiver settings.

## Delivery contract

Primary capture: `inputs/packet-capture.csv`. Additional acquisition/policy inputs are supplied in `inputs/` and must retain their semantics.

Required delivery: `out/packet-admissions.csv`, `out/packet-window.md`. Save the machine result in `result.json`; the domain reports above are part of completion, not optional decoration.

If native parsing or a semantic precondition fails, return the specific input problem and request a corrected capture. Do not reuse files from a previous run. All operations are offline and operate on the supplied capture.
