---
name: capability-coverage-register
description: Identify entities meeting every required capability and deliver a gap register without treating duplicate evidence as extra coverage.
---
# Capability coverage qualification
Use `inputs/capability-evidence.ndjson` as entity/attribute evidence and `assets/required-capabilities.json` as the required set. Entity identifiers retain their original JSON type. This is an all-required qualification, not a count threshold.

Run the execution sequence below. Duplicate evidence is audited and contributes once. Each observed entity gets its complete missing-capability set. With an empty requirement, every observed entity qualifies; with no observed entities, none are invented. Inspect `outputs/coverage-gaps.csv` for the reason a nonqualifying entity was withheld.

Deliver `outputs/qualified-entities.ndjson`, `outputs/coverage-gaps.csv` and `outputs/evidence-control.json`, plus the sorted machine list in `result.json`. The control shows duplicate evidence and vacuous-requirement status. Do not consult external credential stores or assert that the supplied evidence is independently certified.
