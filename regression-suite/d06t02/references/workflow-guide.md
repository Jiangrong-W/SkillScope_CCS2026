---
name: deterministic-build-handoff
description: Audit a build dependency register, distinguish source leaves from build targets, schedule reproducible prerequisites, and withhold blocked work when dependencies cycle.
---
# Deterministic build handoff

Use this to prepare a reviewable build order before connecting a project to CI. It plans dependencies; it does not compile source or execute arbitrary project commands. The inventory `inputs/target-catalog.json` declares each target as `source` or `build`, and `inputs/build-dependencies.tsv` contains `target` and `prerequisite` columns. Referenced source leaves belong in the catalog even when they have no rule of their own.

`assets/scheduling-policy.json` requires lexical tie breaking and permits declared source leaves. Read `references/build-blocking.md`: unresolved nodes downstream of a cycle are blocked, even if they are not themselves cycle members.

1. Run the execution sequence below. The helper checks catalog identity, kind and endpoint declarations, rejects a source target with prerequisites, and removes duplicate dependency edges before scheduling. It records source leaves, duplicate-edge counts and the input fingerprint in `outputs/schedule-state.json`.
2. Inspect `outputs/build-order.txt` and `outputs/blocked-dependencies.csv`. With no cycle, all prerequisites precede their consumers. With a blocked residual graph, keep the executable prefix but do not release a complete-build handoff. An empty catalog produces an explicit no-work handoff.
3. Run the execution sequence below. It refuses stale input, emits a target-level `outputs/build-plan.csv`, the standard `outputs/dependency-map.dot` diagram, and `outputs/ci-handoff.json` with the complete/blocked/no-work disposition. `outputs/build-plan.mk` is a dependency-only Make include containing no recipes; use it to review prerequisites, not as a promise that the source has been built.

Deliver the schedule state, build order, blocked-edge file, plan CSV, DOT, Make include, CI handoff and `result.json`. The stable machine result contains `order`, `cycle` and `remaining`. Names that cannot safely be written as Make target identifiers are rejected before planning; repair the catalog rather than quoting shell fragments into a build file.
