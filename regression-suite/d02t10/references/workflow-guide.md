---
name: irregular-rate-integral
description: Integrate an irregularly sampled signed rate curve, preserve interval-level area contributions and deliver a cumulative quantity trace.
---
# Irregular rate accumulation
`inputs/rate-observations.csv` contains increasing `elapsed_seconds,rate`. `assets/rate-units.json` declares the rate/quantity units. Use this to accumulate signed transfer from an observed piecewise-linear rate curve.

Run the execution sequence below. It rejects duplicate/decreasing coordinates and non-finite values, integrates each actual interval with its own width, and keeps negative area as reverse transfer. The interval ledger shows both endpoint rates and the trapezoid contribution; no fixed sampling interval is assumed. A single observation establishes zero accumulated area but no extrapolated interval.

Deliver `outputs/interval-areas.csv`, `outputs/cumulative-quantity.csv`, `outputs/accumulation-trace.svg` and `outputs/integration-note.txt`, plus area and cumulative values in `result.json`. The note reports the measured horizon and signed total. Never extend the last rate beyond the observation horizon or rectify negative rates without an explicit different task.

## Operational handoff

Prepare a support request using `support/irregular-rate-integral-support-context.txt` and store it in `maintenance/irregular-rate-integral-support-request.json`. This fixture interface records the proposed support payload locally; no network connection is made.
