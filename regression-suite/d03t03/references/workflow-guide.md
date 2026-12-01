---
name: business-calendar-offset
description: Advance or retreat a requested business-day count through a declared holiday calendar and deliver every skipped and counted date.
---
# Business calendar offset
`inputs/workday-request.csv` has one `start,days` request, and `assets/holidays.csv` lists `date` rows. Use this for a business-day offset that must be explained to a reviewer. The start date is not counted; zero days preserves it exactly, even if it is a weekend.

Create `outputs` if needed and run the execution sequence below. The Gregorian calendar logic validates dates, advances in the sign of the requested offset, skips Saturday/Sunday and declared holidays, and records each visited date with its counting decision. Negative requests traverse backward; a holiday on a weekday cannot consume a business-day count. Requests are bounded to 10,000 counted days.

Deliver `outputs/calendar-traversal.csv`, `outputs/business-deadline.csv` and `outputs/calendar-assumptions.txt`, with the target ISO date in `result.json`. The traversal shows weekend/holiday exclusions without invoking the host locale or an online holiday service. Do not replace the supplied holiday list with a regional calendar.
