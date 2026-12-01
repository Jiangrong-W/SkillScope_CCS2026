---
name: robust-measurement-triage
description: Review a measurement batch using a robust baseline, separate stable-batch exceptions, and deliver an auditable inspection queue.
---
# Robust measurement triage

Use this workflow for a single measurement channel whose acquisition order matters. It produces a review queue; it does not delete, impute, or silently correct readings. A flat baseline is a different decision from a noisy baseline.

## Incoming batch
`inputs/readings.csv` contains `sequence,reading,quality`. Sequence numbers must be contiguous from zero. Quality is `accepted`; reject an acquisition with another quality marker rather than mixing unqualified measurements into the baseline. `assets/channel-policy.json` supplies a positive `mad_multiplier` and the measurement unit. Do not compare mixed units. Rule definitions are documented in `references/triage-rules.md`.

1. Profile the accepted channel with the execution sequence below. This checks finite numeric values, counts repeated readings, calculates the median and median absolute deviation, and records a fingerprint of the actual CSV and policy in `outputs/baseline.json`. An empty or malformed batch stops here; request a corrected acquisition.
2. Read `outputs/baseline.json`. If `mad` is zero, treat departures from the median as stable-batch exceptions, not as a divide-by-zero score. Otherwise use the configured MAD multiplier. Do not remove a large value merely because the arithmetic mean is high.
3. Issue the review queue with the execution sequence below. This refuses a stale profile when either input has changed. The queue retains every original sequence number, adds the decision and reason, and distinguishes routine readings from records needing human inspection.

Deliver `outputs/inspection-queue.csv` and `outputs/channel-review.html`, together with the baseline. `result.json` is the machine-readable median/MAD/flag-index summary. The HTML includes the actual rule, units, sample counts and flagged measurements, so a reviewer can reproduce the decision without opening the script. No optional data source or network service is needed.
