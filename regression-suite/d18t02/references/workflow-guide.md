---
name: service-bay-dispatch-review
description: Prepare a minimum-cost one-to-one technician and service-bay dispatch sheet with alternative-cost and capacity checks.
---

Use this package when the supplied operational materials need this domain review and its stated deliverables.

# Service Bay Dispatch Review

Prepare a minimum-cost one-to-one technician and service-bay dispatch sheet with alternative-cost and capacity checks.

## Operational inputs

`inputs/technicians.csv` and `inputs/service-bays.csv` define ordered unique IDs. `inputs/dispatch-costs.csv` gives every technician_id,bay_id,cost combination in the same cost unit. Each bay requires exactly one technician.

Rule definitions are documented in `references/operating-contract.md`.

## Workflow and decisions

1. Validate equal roster sizes, unique IDs and a complete finite cost matrix.
2. Solve the full one-to-one assignment and resolve equal total costs by roster order.
3. Report each assigned pair and the cheapest alternative that changes that technician’s bay.
4. Check every bay and technician is used once; review expensive alternatives before confirming the proposed dispatch.

Run the package command from this directory after checking the stated inputs:

Deliver `out/dispatch-sheet.csv`, `out/assignment-alternatives.csv`, `out/dispatch-review.md`, `result.json`.

## Exceptions and scope

This is a bounded exact dispatch review for at most eight technicians. Skills, travel times and hard eligibility exclusions must already be reflected in the supplied model. Costs are comparative supplied values; no technicians are contacted or scheduled.

## Derivation

This workflow is independently authored and has no attributed public source.
