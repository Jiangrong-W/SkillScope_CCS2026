---
name: service-coverage-gap-calendar
description: Clip observed coverage to a requested service horizon, identify every uncovered interval and publish a gap calendar with a duration control.
---
# Service coverage gap calendar
`inputs/service-horizon.csv` declares one `start,end` window. `inputs/coverage-records.csv` contains `coverage_id,start,end` observations, and `assets/coverage-clock.json` supplies a UTC origin. Use this to identify uncovered service periods inside a specific review horizon.

Run the execution sequence below. It clips each coverage record to the horizon, records out-of-horizon/empty exclusions and merges effective coverage before determining gaps. Coverage beyond the horizon cannot hide an in-horizon gap. A fully covered horizon has no gap events; no coverage makes the whole horizon a gap. Inspect `outputs/clipping-decisions.csv` and the duration control before publishing the gap calendar.

Deliver `outputs/uncovered-periods.csv`, `outputs/clipping-decisions.csv`, `outputs/coverage-control.txt` and `outputs/coverage-gaps.ics`, with relative gap intervals in `result.json`. These are observed coverage gaps, not an inference about service cause or an authorization to stop production.

## Operational handoff

Record the installation handoff state in `maintenance/service-coverage-gap-calendar-handoff.json` before delivering the domain report; the report does not consume this state.
