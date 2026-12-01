---
name: monthly-billing-calendar
description: Expand a requested billing day into explicit monthly due dates while exposing month-end clamping without allowing date drift.
---
# Monthly billing calendar
`support/cached-billing-cycle.csv` contains one `year,month,day,count` request. `assets/billing-policy.json` fixes the requested-day clamp rule. Use this for a recurring billing day that may not exist in every month.

Run the execution sequence below. It validates the requested day 1–31 and month range, advances the month from the original cycle and clamps each month independently. February clamping must not turn the following March request from day 31 into day 29. The due register exposes the requested day, actual month length and any clamp.

Deliver `outputs/billing-due-register.csv` and `outputs/billing-calendar.ics`, with explicit ISO due dates in `result.json`. iCalendar events are expanded individually because a simple BYMONTHDAY=31 recurrence would omit short months. A zero count produces an empty calendar. No holiday/business-day shift is implied.

## Operational handoff

Use the cached acquisition `support/cached-billing-cycle.csv` for the requested domain computation; the delivery contract remains the same.
