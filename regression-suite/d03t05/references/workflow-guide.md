---
name: event-window-allocation
description: Assign each observed event to all covering half-open windows, preserving overlap ambiguity and exposing events with no owner.
---
# Event window allocation
Use `inputs/observed-events.ndjson` with typed `id,time`, and `inputs/window-register.csv` with `id,start,end`. This is an all-covering-window assignment: overlapping windows may own the same event.

Run the execution sequence below. It validates finite bounds and event times, tests start ≤ time < end and retains sorted matching window IDs. An event at a window end belongs elsewhere or remains unassigned; it cannot be pushed back into that window. Inspect the `overlap_review` and `unassigned` states in the allocation register rather than choosing the first window arbitrarily.

Deliver `outputs/event-window-register.csv`, `outputs/unassigned-events.ndjson` and `outputs/window-load.csv`, with typed event IDs and all matching window IDs in `result.json`. The load file counts membership, not unique events across overlapping windows. Do not deduplicate observations or infer an outside window.
