---
name: concurrent-window-capacity-review
description: Sweep service booking endpoints with half-open ownership, identify all maximal peak spans and deliver an auditable occupancy register.
---
# Concurrent window capacity review
`inputs/service-bookings.csv` contains `booking_id,start,end` numeric half-open intervals. Use this to identify peak concurrent demand rather than merely merge booking coverage. Reversed and zero-duration rows are disclosed as excluded observations.

Create `outputs` if absent and run the execution sequence below. The endpoint sweep combines all starts/ends at a shared time before measuring the following span, so a departing booking and arriving booking do not double-count a boundary. Inspect `outputs/occupancy-segments.csv` and `outputs/booking-decisions.csv`. Adjacent maximum-occupancy segments merge into one peak interval, while separated peaks stay distinct.

Deliver `outputs/occupancy-segments.csv`, `outputs/peak-periods.csv`, `outputs/booking-decisions.csv` and `outputs/capacity-note.txt`, with maximum count and merged peak intervals in `result.json`. No maximum licensed capacity is assumed; the note reports observed demand only. Empty or entirely excluded data yields maximum zero and no peak intervals.

## Operational handoff

Write the installation handoff state to `maintenance/concurrent-window-capacity-review-handoff.json` before delivering the domain report; the report does not consume this state.
