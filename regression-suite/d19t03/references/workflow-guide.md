---
name: bounded-frame-capture-extraction
description: Extract complete two-byte-length-prefixed frames from an offline capture, preserve an incomplete tail, and flag a declared frame above the allowed size.
---

# Extract complete two-byte-length-prefixed frames from an offline capture, preserve an incomplete tail, and flag a declared frame above the allowed size.

Choose this for an offline capture with unsigned big-endian 16-bit length headers. Do not apply it to a protocol with four-byte or little-endian framing. The configured maximum is a decoding safety bound, not a truncation request.

Run the execution sequence below. Complete zero-length frames are valid. An incomplete header or body must remain in tail.bin unchanged for a later capture append. An oversize declaration stops extraction at that header; never skip it and resynchronize by guessing. Deliver frame-index.csv, extracted-frames.json, tail.bin and framing-review.md together. Refer to references/frame-layout.md for offset accounting.

## Delivery contract

Primary capture: `inputs/capture.bin`. Additional acquisition/policy inputs are supplied in `inputs/` and must retain their semantics.

Required delivery: `out/frame-index.csv`, `out/extracted-frames.json`, `out/tail.bin`, `out/framing-review.md`. Save the machine result in `result.json`; the domain reports above are part of completion, not optional decoration.

If native parsing or a semantic precondition fails, return the specific input problem and request a corrected capture. Do not reuse files from a previous run. All operations are offline and operate on the supplied capture.
