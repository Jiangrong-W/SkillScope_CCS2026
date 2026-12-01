---
name: access-policy-decision-review
description: Evaluate a proposed access policy against supplied request contexts and produce an approval review matrix.
---

# Evaluate a proposed access policy against supplied request contexts and produce an approval review matrix.

Use this workflow to evaluate a proposed access policy against supplied request contexts and produce an approval review matrix.

## Operational decisions

1. Validate exactly one supported policy operator per AST node.
2. Evaluate supplied request contexts recursively with explicit all/any/not/eq/in semantics.
3. Publish an allow/deny matrix and counts; an empty any denies while an empty all permits.
4. Review denied requests without weakening the policy or contacting a service.

## Inputs and delivery

The main native input is `inputs/access-review.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/access-decisions.csv`, `deliverables/policy-review.json`, `deliverables/workflow-data.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

Only finite supplied contexts and the documented Boolean operators; not runtime identity or external authorization verification. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
