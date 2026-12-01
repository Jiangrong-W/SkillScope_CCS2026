---
name: availability-calendar-consolidation
description: Consolidate overlapping or touching availability windows, preserve excluded span evidence and publish a UTC calendar of observed availability.
---
# Availability calendar consolidation
`inputs/availability-windows.csv` has `window_id,start_seconds,end_seconds` relative to the UTC origin in `assets/window-clock.json`. Use this to combine overlapping exports into a calendar without duplicating available duration.

Run the execution sequence below. Empty or reversed spans are excluded with reasons. Positive spans are sorted; touching endpoints count as one continuous window. Each retained source span is assigned to its consolidated calendar window, so a merged entry remains traceable. Inspect `outputs/span-decisions.csv` before interpreting excluded records as an absence of availability.

Deliver `outputs/consolidated-windows.csv`, `outputs/span-decisions.csv` and `outputs/availability.ics`, plus consolidated relative intervals in `result.json`. The iCalendar contains explicit UTC start/end events rather than a guessed recurring rule. Do not enlarge gaps or invent a window for an invalid span.
