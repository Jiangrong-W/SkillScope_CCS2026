# Outcome and evidence contract

Read nested testcase records in document order. XML namespace prefixes do not affect element roles. `error > failure > skipped > passed` prevents a testcase with both error and failure elements from being counted twice. Missing time means zero; malformed, negative and infinite times are rejected.

The CSV columns are classname, test, outcome, seconds and message. A missing name receives an observation identifier. Duplicate classname/name pairs are retained and trigger review because retries and duplicate exports cannot be distinguished from these fields alone. The release gate does not assess code coverage, test relevance or whether the CI runner was trustworthy.
