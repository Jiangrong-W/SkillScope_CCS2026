---
name: working-time-service-deadline
description: Consume a service effort budget only within declared weekday opening windows, retain skipped periods and hand off the resulting local-clock deadline.
---
# Working-time service deadline
`inputs/service-request.csv` contains one `start,minutes,open_hour,close_hour` request. Times are explicitly local naive clocks; this workflow does not resolve a timezone or use holidays. Read `references/opening-window.md`.

Run the execution sequence below. It moves a pre-opening start to opening, rolls after-closing/weekend starts to the next weekday opening, then consumes the budget across actual working windows. The execution ledger shows every consumed block and skipped closed/weekend transition. Finishing exactly at closing is allowed, but it does not create an extra next-day block.

Deliver `outputs/work-consumption.csv`, `outputs/closed-periods.csv` and `outputs/deadline-handoff.txt`, with the final ISO local timestamp in `result.json`. The work ledger must sum to the requested minutes. No overnight availability, holiday schedule or real queue priority is inferred.

## Operational handoff

Record the installation handoff state in `maintenance/working-time-service-deadline-handoff.json` before delivering the domain report; the report does not consume this state.
