---
name: rate-policy-offline-admission
description: Replay a rate policy over recorded request arrivals and produce an admission ledger plus earliest-retry guidance for rejected requests.
---

# Replay a rate policy over recorded request arrivals and produce an admission ledger plus earliest-retry guidance for rejected requests.

Use this to assess a proposed rate policy on an arrival log. Times are elapsed seconds from the receiver epoch; costs are abstract tokens. Do not equate admission with HTTP success. Validate nondecreasing arrival times before replay.

Run the execution sequence below. Review the balance after each decision and retry-after guidance. A request larger than capacity can never be admitted unchanged. With zero refill, a rejected request has no finite retry time. The helper emits these cases explicitly rather than dividing by zero. Read references/token-semantics.md if deciding whether an initial burst was permitted.

## Delivery contract

Primary capture: `inputs/request-arrivals.csv`. Additional acquisition/policy inputs are supplied in `inputs/` and must retain their semantics.

Required delivery: `out/admission-ledger.csv`, `out/rate-policy-review.md`. Save the machine result in `result.json`; the domain reports above are part of completion, not optional decoration.

If native parsing or a semantic precondition fails, return the specific input problem and request a corrected capture. Do not reuse files from a previous run. All operations are offline and operate on the supplied capture.
