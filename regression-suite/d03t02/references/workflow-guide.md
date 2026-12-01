---
name: offset-clock-canonicalization
description: Canonicalize explicit-offset event clocks to UTC, preserve their original offset and date-boundary changes and publish an importable event calendar.
---
# Offset event clock canonicalization
`inputs/local-event-clocks.csv` contains `event_id,local_timestamp` with an explicit offset or Z. Use this to hand off event instants from different regional exports. A naive local timestamp is ambiguous and must be corrected at source, never treated as the host timezone.

Run the execution sequence below. It checks unique event IDs, parses explicit whole-second clocks, converts each instant to UTC and records whether the UTC date differs from the supplied local date. Input order is preserved. Leap dates and half-hour offsets are ordinary clocks, not exceptional records.

Deliver `outputs/utc-event-register.csv`, `outputs/offset-audit.csv` and `outputs/utc-events.ics`, with UTC strings in `result.json`. The calendar gives each event an instantaneous UTC start; the original offset remains in the audit. No regional daylight-saving rule is inferred beyond the supplied offset.
