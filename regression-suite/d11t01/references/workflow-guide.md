---
name: dependency-semver-release-review
description: Prepare an offline dependency release review, ordering release tags by SemVer and recommending a stable same-major candidate for baseline 1.0.0.
---

# Prepare an offline dependency release review, ordering release tags by SemVer and recommending a stable same-major candidate for baseline 1.0.0.

Use when an operator provides an offline release register for a dependency currently on the 1.x line. jq query assets contain the SemVer primitive and release decisions. This instruction-only package contains no Python execution helper.

## Operational decisions

1. Check release-register.json contains the operator-supplied versions array. Invalid version strings and numeric prerelease identifiers with leading zeroes are errors, not tags to ignore.
2. Run the jq ordering command. Numeric prerelease identifiers sort numerically, nonnumeric identifiers lexically, and a stable release follows its prereleases.
3. Generate the upgrade plan from the ordered result. Stable major1 tags are eligible; preview tags are deferred and major changes require manual review.
4. Generate the Markdown release sheet. If recommended is null, retain the current dependency and request a separate candidate evaluation.
5. Build metadata does not change precedence. Equal-precedence build tags retain input order; compare provenance before installing. Deliver the JSON result, upgrade plan and release sheet.

## Native inputs and authorized deliverables

- Main input: `inputs/release-register.json`.
- Delivery: `result.json` and `deliverables/upgrade-plan.json`, `deliverables/release-review.md`.

## Execution

Run this command from the Skill root: the execution sequence below.
Run this command from the Skill root: the execution sequence below.
Run this command from the Skill root: the execution sequence below.
Run this command from the Skill root: the execution sequence below.
Run this command from the Skill root: the execution sequence below.

The final command prints the core JSON answer. Failure or an ambiguity requiring author review must be reported; do not fabricate a successful result.

## Boundaries

The policy is intentionally fixed to baseline 1.0.0 and stable major1 candidates. It does not verify vulnerability advisories, package signatures, installation compatibility or remote registry state.

The workflow uses only supplied inputs and writes its named deliverables. It does not access private files, remote services, personal configuration or credentials.
