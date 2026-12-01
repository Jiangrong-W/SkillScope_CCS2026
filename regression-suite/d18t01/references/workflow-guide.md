---
name: indivisible-cargo-dispatch-plan
description: Select an indivisible cargo manifest under a discrete vehicle-capacity limit and explain loaded, deferred and mandatory items.
---

Use this package when A local dispatch planner needs a reproducible packing proposal with a load sheet and capacity-value tradeoff table.

# Cargo dispatch planning

Create a reviewable load proposal, keeping each item indivisible. Rule definitions are documented in `references/dispatch-rules.md`.

## Inputs

`inputs/cargo.csv` contains `item_id,weight,value,required`. Weight and value are nonnegative integer units. Required is exactly yes or no. `inputs/vehicle.ini` supplies `[vehicle] capacity` in the same discrete weight unit. Do not round measurements from incompatible units into this solver without an explicit conversion policy.

## Planning steps

1. Confirm the manifest, capacity unit and mandatory flags. Missing or duplicate item IDs stop planning. If mandatory cargo exceeds capacity, resolve that conflict before preparing a load sheet.
2. Run the planner:

   

3. Review `out/load-sheet.csv`: mandatory items are reserved first, then optional items maximize total supplied value within remaining capacity. Ties prefer lower total weight and then earlier manifest indices.
4. Inspect `out/capacity-frontier.csv` when considering a different vehicle limit. The table shows how supplied value changes with capacity; a capacity change requires a new requested scenario, rather than silently overloading the vehicle.
5. Deliver `out/dispatch-plan.md`, the load sheet, frontier and `result.json`. If no item fits, return an empty proposal with the original capacity and deferred items documented.

Capacity is bounded to 200,000 discrete units for this offline dynamic-programming implementation. This workflow does not handle multi-dimensional volume, hazardous compatibility, route order or actual vehicle control. Review those constraints separately before loading.

## Adaptation

The pinned pymoo Skill documents binary-variable optimization. This package independently specializes that capability to a discrete dispatch review using a deterministic standard-library optimizer and operational CSV artifacts. It does not call pymoo or claim this cargo workflow exists upstream. See `references/source-adaptation.md`.
