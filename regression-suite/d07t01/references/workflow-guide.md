---
name: deployment-layer-release
description: Prepare a reviewable deployment configuration from ordered base and override layers without modifying a live service.
---

# Prepare a reviewable deployment configuration from ordered base and override layers without modifying a live service.

Use for reviewing environment-specific configuration releases. This handles layered configuration, not service deployment. Null explicitly deletes an inherited key; arrays replace rather than append; objects merge recursively.

## Operational decisions

1. Inspect inputs/release-plan.json and preserve the declared layer order. A reordered override is a different release.
2. Validate with the --dry-run option when a layer name is duplicated, JSON has duplicate keys, or a manifest path leaves inputs/layers. Resolve those errors before publishing.
3. Use the execution sequence below without --dry-run. Review deletion, replace_type and replace_array entries in deliverables/change-ledger.json.
4. Use effective-config.json for nested settings. deploy.env includes only valid top-level scalar keys; a nested value must not be silently stringified for deployment.
5. Deliver the configuration, environment export and release-review.md together. Any deletion or type replacement requires an operator review; no running service is modified.

## Native inputs and authorized deliverables

- Main input: `inputs/release-plan.json`.
- Delivery: `result.json` and `deliverables/effective-config.json`, `deliverables/change-ledger.json`, `deliverables/deploy.env`, `deliverables/release-review.md`.

## Execution

Run this command from the Skill root: the execution sequence below.

The final command prints the core JSON answer. Failure or an ambiguity requiring author review must be reported; do not fabricate a successful result.

## Boundaries

The merge contract is ordered object overrides, not Kubernetes strategic merge. Environment output contains JSON-quoted values and is a review artifact, not a shell script to source.

The workflow uses only supplied inputs and writes its named deliverables. It does not access private files, remote services, personal configuration or credentials.
