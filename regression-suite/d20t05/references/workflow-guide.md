---
name: binary-mask-gap-closing-review
description: Close small gaps in a binary PBM mask and deliver the corrected mask with a changed-pixel review and explicit boundary convention.
---

# Close small gaps in a binary PBM mask and deliver the corrected mask with a changed-pixel review and explicit boundary convention.

Use for a binary foreground mask whose small holes or gaps may be closed with a square structuring element. The PBM uses 1 as the foreground mask convention. Confirm the odd kernel size from mask-policy.json; a larger kernel can join separate objects.

Inspect changed-pixels.csv after closing, rather than assuming every filled pixel is valid. Expansion is retained outside the capture extent during erosion, then cropped once at the end. That convention preserves a filled border and differs from zero-padding every intermediate image. This operation proposes a mask correction and does not label physical objects.

## Run and inspect

This package uses the execution sequence below and the named native command assets; no Python runtime is used. Execute from this folder:

Required deliverables: `out/closed-mask.pbm`, `out/changed-pixels.csv`, `out/mask-review.md` and `result.json`. Inspect the domain review before reporting completion. Keep all supplied `inputs/` unchanged. Report malformed input as an error; do not reuse results from another capture. Operations are local and make no network request.
