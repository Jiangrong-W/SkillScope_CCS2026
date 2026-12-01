---
name: calibration-line-review
description: Fit a straight calibration line from paired reference and instrument observations, disclose residuals and hand off a local calibration chart.
---
# Calibration line review
Use `inputs/calibration-pairs.csv` with `reference_value,observed_value` columns. These are already authorized paired observations of the same channel, not two unpaired distributions. `assets/calibration-units.json` names the two units; read `references/fit-limits.md`.

Run the execution sequence below. It verifies finite pairs and nonconstant references, fits slope/intercept by ordinary least squares, and preserves a residual for every pair. A zero slope is valid when the instrument observations are constant. A nonzero residual sum of squares is disclosed rather than forcing the line through selected points.

Deliver `outputs/calibration-coefficients.csv`, `outputs/calibration-residuals.csv` and `outputs/calibration-chart.svg`, plus slope/intercept/SSE in `result.json`. The SVG displays actual points and the fitted line, not a synthetic ideal series. This fit is a local numerical workpaper, not certification or a device configuration change.
