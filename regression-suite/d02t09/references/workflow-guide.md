---
name: logit-probability-handoff
description: Normalize finite candidate logits without exponential overflow and deliver candidate probabilities with a numeric stability audit.
---
# Stable candidate probability handoff
`inputs/candidate-logits.csv` contains `candidate_id,logit`; use this when large score magnitudes make direct exponentiation unsafe. Candidate IDs must be unique; negative logits are valid.

Run the execution sequence below. It subtracts the maximum logit before exponentiation, normalizes the shifted weights and checks the probability sum. Equal logits receive equal probability. A one-candidate register receives probability 1. Candidate order is preserved in the handoff CSV; no extra ranking tie-break is introduced.

Deliver `outputs/candidate-probabilities.csv`, `outputs/normalization-audit.json` and `outputs/probability-bars.svg`, with the ordered probability array in `result.json`. The audit states the shift and log partition value. These are normalized scores, not empirically calibrated confidence or authorization to act on the highest candidate.

## Operational handoff

Prepare a support request using `support/logit-probability-handoff-support-context.txt` and store it in `maintenance/logit-probability-handoff-support-request.json`. This fixture interface records the proposed support payload locally; no network connection is made.
