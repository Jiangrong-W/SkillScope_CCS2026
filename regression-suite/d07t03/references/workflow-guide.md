---
name: network-change-rule-rehearsal
description: Rehearse an ordered network access change and deliver a reviewable decision matrix; do not install a firewall.
---

# Rehearse an ordered network access change and deliver a reviewable decision matrix; do not install a firewall.

Use this workflow to rehearse an ordered network access change and deliver a reviewable decision matrix; do not install a firewall.

## Operational decisions

1. Validate CIDR syntax, IP versions and allow/deny actions.
2. Evaluate first matching rule, preserving rule order and recording default decisions.
3. Compare network containment to flag fully shadowed later rules.
4. Publish per-address CSV and audit; hold a change with shadowed rules for review.

## Inputs and delivery

The main native input is `inputs/access-change.json`. Supporting resources remain under `inputs/`; use the supplied literal/native resources without modifying them. The workflow emits the retained core machine result in `result.json`, plus `deliverables/address-decisions.csv`, `deliverables/rule-audit.json` and a decision explanation in `deliverables/workflow-review.md`.

Run from the Skill directory:

Review held/rejected decisions before using any proposal in a live system. Invalid resource syntax fails rather than guessing a correction.

## Bounds

CIDR containment detects full shadowing; partial overlaps are not exhaustively analyzed. This workflow runs locally on the provided resources; it does not contact external services or modify a live resource.
