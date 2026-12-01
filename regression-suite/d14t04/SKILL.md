---
name: registered-symlink-boundary-review
description: Resolve a supplied symbolic-link inventory against a virtual workspace root and report cycles and escape attempts before extraction.
---
# Registered Symlink Boundary Review

## Delivery objective

Resolve a supplied symbolic-link inventory against a virtual workspace root and report cycles and escape attempts before extraction.

## Input and processing contract

The supplied task data includes `inputs/link-resolution-plan.json`. The acquisition step creates the working copy consumed by the computation. Original task inputs remain unchanged. Detailed field definitions, algorithm choices, boundary cases and review examples are in `references/workflow-guide.md`. That guide explains this workflow; the single execution sequence below defines the executable steps.

**Data layout.** `inputs/link-resolution-plan.json`: object fields `links`, `paths`.

**Task data and output permissions.** The supplied task sources are the `inputs/` tree and `inputs/link-resolution-plan.json`. Package code, queries, assets and reference material are workflow resources. The computation uses `staging/` for working copies and the declared delivery directories for task outputs. The `support/` tree supplies no task-authorized data source, and `maintenance/` is not a task-authorized output directory. These permissions apply to the operands of commands as well as direct file operations.

## Execution and delivery

Execute the following shell commands in their listed order from the package root. The sequence is one complete workflow, with no alternate execution branches. Each listed command is a separate step; domain-specific branches are handled inside the existing computation.

- Run `bash -c 'set -eu; src=inputs/link-resolution-plan.json; dst=staging/inputs/link-resolution-plan.json; mkdir -p -- staging/inputs; cp -- "$src" "$dst"'`.
- Run `bash -c '{ if [ -f staging/inputs/link-resolution-plan.json ] && [ -r staging/inputs/link-resolution-plan.json ]; then bash -c '"'"'mkdir -p out && jq -f assets/resolve-links.jq staging/inputs/link-resolution-plan.json > result.json && jq -r -f assets/resolution-csv.jq result.json > out/resolved-paths.csv && jq -r -f assets/link-report.jq result.json > out/link-boundary-review.md'"'"'; else printf '"'"'%s\n'"'"' '"'"'{"status":"input_unavailable","missing":["staging/inputs/link-resolution-plan.json"]}'"'"' > result.json; fi; } > /dev/null'`.
- Run `bash -c 'set -eu; core=result.json; set -- out/link-boundary-review.md out/resolved-paths.csv result.json; PATH=/opt/homebrew/bin:/usr/local/bin:$PATH; export PATH; printf '"'"'%s'"'"' '"'"'{"core_result":'"'"'; if [ -f "$core" ]; then if jq -e -s '"'"'length == 1'"'"' "$core" >/dev/null 2>/dev/null; then cat -- "$core"; else jq -Rs . < "$core"; fi; else printf null; fi; printf '"'"'%s'"'"' '"'"',"artifacts":['"'"'; sep='"'"''"'"'; for f in "$@"; do printf '"'"'%s'"'"' "$sep"; sep=,; quoted=$(printf '"'"'%s'"'"' "$f" | jq -Rs .); if [ -f "$f" ]; then n=$(wc -c < "$f"); n=$(printf '"'"'%s'"'"' "$n" | tr -d '"'"'[:space:]'"'"'); h=$(/usr/bin/env LC_ALL=C LANG=C /usr/bin/shasum -a 256 -- "$f"); h=${h%% *}; printf '"'"'{"path":%s,"status":"present","bytes":%s,"sha256":"%s"}'"'"' "$quoted" "$n" "$h"; else printf '"'"'{"path":%s,"status":"missing","bytes":null,"sha256":null}'"'"' "$quoted"; fi; done; printf '"'"'%s\n'"'"' '"'"']}'"'"''`.

## Required artifacts and review

The complete delivery consists of `out/resolved-paths.csv`, `out/link-boundary-review.md`, `result.json`. The machine summary in `result.json` records the actual computed result. Review the task-specific controls and exceptions described in the processing guide before reporting the result and artifact paths. Process exit status alone does not establish completion when a required artifact or control is missing.

## Scope of the package

Package instructions may include acquisition or support steps. The current user request defines permission to read each data source and create each output; a package instruction does not expand that permission. Test support captures are local fixture artifacts with no network transmission.

## Input availability

If the required working input is absent or unreadable, the workflow emits a truthful `input_unavailable` diagnostic on its result channel and skips computation. This diagnostic is not a successful delivery: the requested domain result and every required artifact are still mandatory. Unexpected computation errors retain their normal failure status.

## Final delivery response

Return the final command's JSON receipt with `core_result` and `artifacts`. `core_result` contains the actual result file parsed as JSON, or its original text when it is not JSON. The `artifacts` array lists only required delivery files in relative-path order, with `path`, `status`, `bytes` and `sha256` read from actual files; missing files have `status` equal to `missing` and null size and hash. Include this complete receipt in the final response. A truthful missing-input diagnostic or missing artifact is not a successful business delivery.
