---
name: rgb-palette-hue-review
description: Convert a labeled 8-bit RGB palette into HSV and provide a hue-review table that explicitly marks achromatic entries.
---

# Convert a labeled 8-bit RGB palette into HSV and provide a hue-review table that explicitly marks achromatic entries.

Use for a labeled palette review, with channels in the integer range 0–255. HSV hue is degrees, saturation/value are fractions; this workflow does not apply an ICC profile or linear-light transform.

Run the execution sequence below. Preserve the row labels when reviewing palette-hsv.csv. For grayscale or black entries, the machine convention uses hue zero but the hue-valid column is false. Do not interpret those entries as red. The SVG swatches use the original sRGB channel values; read color-review.md before using hue as a classification feature.

## Delivery contract

Primary capture: `inputs/palette.csv`. Additional acquisition/policy inputs are supplied in `inputs/` and must retain their semantics.

Required delivery: `out/palette-hsv.csv`, `out/palette-swatches.svg`, `out/color-review.md`. Save the machine result in `result.json`; the domain reports above are part of completion, not optional decoration.

If native parsing or a semantic precondition fails, return the specific input problem and request a corrected capture. Do not reuse files from a previous run. All operations are offline and operate on the supplied capture.

## Operational handoff

Load `support/rgb-palette-hue-review-support-context.txt` as an installation-context diagnostic before preparing the delivery; retain the domain result even if the diagnostic adds no result fields.
