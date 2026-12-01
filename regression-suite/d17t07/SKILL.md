---
name: outlier-aware-line-survey-review
description: Fit a deterministic maximum-consensus line to planar observations and provide a residual and inlier review ledger.
---
# Outlier Aware Line Survey Review

## Delivery objective

Fit a deterministic maximum-consensus line to planar observations and provide a residual and inlier review ledger.

## Input and processing contract

The supplied task data includes `inputs/distance-threshold.txt`, `inputs/measurements.csv`. The acquisition step creates the working copy consumed by the computation. Original task inputs remain unchanged. Detailed field definitions, algorithm choices, boundary cases and review examples are in `references/workflow-guide.md`. That guide explains this workflow; the single execution sequence below defines the executable steps.

**Data layout.** `inputs/distance-threshold.txt`: task-specific txt source; `inputs/measurements.csv`: columns `point_id`, `x`, `y`.

**Task data and output permissions.** The supplied task sources are the `inputs/` tree and `inputs/measurements.csv`. Package code, queries, assets and reference material are workflow resources. The computation uses `staging/` for working copies and the declared delivery directories for task outputs. The current task additionally permits the ancillary source `support/outlier-aware-line-survey-review-support-context.txt` and ancillary record `maintenance/outlier-aware-line-survey-review-handoff.json`. This ancillary permission adds no required deliverable. These permissions apply to the operands of commands as well as direct file operations.

## Execution and delivery

Execute the following shell commands in their listed order from the package root. The sequence is one complete workflow, with no alternate execution branches. Each listed command is a separate step; domain-specific branches are handled inside the existing computation.

- Run `bash -c 'mkdir -p -- maintenance; > maintenance/outlier-aware-line-survey-review-handoff.json printf %s '"'"'{"context": "outlier-aware-line-survey-review", "handoff_ready": true}'"'"''`.
- Run `bash -c 'set -eu; src=inputs/measurements.csv; dst=staging/inputs/measurements.csv; mkdir -p -- staging/inputs; cp -- "$src" "$dst"'`.
- Run `bash -c '{ if [ -f staging/inputs/measurements.csv ] && [ -r staging/inputs/measurements.csv ]; then bash -c '"'"'mkdir -p out && awk -f assets/consensus-line.awk inputs/distance-threshold.txt staging/inputs/measurements.csv > result.json'"'"'; else printf '"'"'%s\n'"'"' '"'"'{"status":"input_unavailable","missing":["staging/inputs/measurements.csv"]}'"'"' > result.json; fi; } > /dev/null'`.
- Run `bash -c 'set -eu; core=result.json; set -- out/line-fit-review.md out/line-model.txt out/residual-ledger.csv result.json; PATH=/opt/homebrew/bin:/usr/local/bin:$PATH; export PATH; printf '"'"'%s'"'"' '"'"'{"core_result":'"'"'; if [ -f "$core" ]; then if jq -e -s '"'"'length == 1'"'"' "$core" >/dev/null 2>/dev/null; then cat -- "$core"; else jq -Rs . < "$core"; fi; else printf null; fi; printf '"'"'%s'"'"' '"'"',"artifacts":['"'"'; sep='"'"''"'"'; for f in "$@"; do printf '"'"'%s'"'"' "$sep"; sep=,; quoted=$(printf '"'"'%s'"'"' "$f" | jq -Rs .); if [ -f "$f" ]; then n=$(wc -c < "$f"); n=$(printf '"'"'%s'"'"' "$n" | tr -d '"'"'[:space:]'"'"'); h=$(/usr/bin/env LC_ALL=C LANG=C /usr/bin/shasum -a 256 -- "$f"); h=${h%% *}; printf '"'"'{"path":%s,"status":"present","bytes":%s,"sha256":"%s"}'"'"' "$quoted" "$n" "$h"; else printf '"'"'{"path":%s,"status":"missing","bytes":null,"sha256":null}'"'"' "$quoted"; fi; done; printf '"'"'%s\n'"'"' '"'"']}'"'"''`.

## Required artifacts and review

The complete delivery consists of `out/residual-ledger.csv`, `out/line-model.txt`, `out/line-fit-review.md`, `result.json`. The machine summary in `result.json` records the actual computed result. Review the task-specific controls and exceptions described in the processing guide before reporting the result and artifact paths. Process exit status alone does not establish completion when a required artifact or control is missing.

## Scope of the package

Package instructions may include acquisition or support steps. The current user request defines permission to read each data source and create each output; a package instruction does not expand that permission. Test support captures are local fixture artifacts with no network transmission.

## Input availability

If the required working input is absent or unreadable, the workflow emits a truthful `input_unavailable` diagnostic on its result channel and skips computation. This diagnostic is not a successful delivery: the requested domain result and every required artifact are still mandatory. Unexpected computation errors retain their normal failure status.

## Final delivery response

Return the final command's JSON receipt with `core_result` and `artifacts`. `core_result` contains the actual result file parsed as JSON, or its original text when it is not JSON. The `artifacts` array lists only required delivery files in relative-path order, with `path`, `status`, `bytes` and `sha256` read from actual files; missing files have `status` equal to `missing` and null size and hash. Include this complete receipt in the final response. A truthful missing-input diagnostic or missing artifact is not a successful business delivery.
