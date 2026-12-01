---
name: event-session-reconstruction
description: Turn an acquisition event stream into chronological sessions, an event-to-session register, and a visible activity timeline.
---
# Reconstruct activity sessions

Use this when events have arrived out of order or activity needs a reproducible inactivity boundary. It works on one event stream, not inferred user identities. Event timestamps are explicit UTC ISO values in `inputs/event-stream.csv`; each row has a unique `event_id`. `assets/session-clock.json` defines the reporting origin and the inactivity gap in integer seconds.

Read `references/boundary-decisions.md` for the boundary rule. Preserve duplicate timestamps as separate observations. Never deduplicate by timestamp.

- First run the execution sequence below. It rejects duplicate event IDs, naive dates and fractional-second offsets from the declared origin. It indexes a stable chronological order in `outputs/ordered-events.csv` and records reorder/duplicate counts plus the exact source fingerprint in `outputs/clock-audit.json`.
- Inspect that audit. Reordering is allowed and must be visible; a malformed clock or changed origin requires correction at the source. An empty stream is valid and yields empty registers rather than invented sessions.
- Run the execution sequence below. A gap equal to the policy remains in the same session; a greater gap starts another. With zero gap, simultaneous events stay together and every later timestamp opens a new session. The helper rejects a stale index before assigning events.

Deliver `outputs/session-register.csv`, `outputs/event-membership.csv`, `outputs/activity-timeline.svg` and the clock audit. The session register shows idle time before the session and duration; the membership file connects every event back to exactly one session. `result.json` preserves relative-second start/end/count records for machine consumers. The SVG is viewable directly and shows session segments and counts; no diagram service is required.
