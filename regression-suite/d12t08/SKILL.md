---
name: python-package-import-preflight
description: Resolve Python relative imports in a supplied package and prepare a packaging issue report.
---
# Resolve Python relative imports in a supplied package and prepare a packaging issue report.

## Delivery objective

Resolve Python relative imports in a supplied package and prepare a packaging issue report.

## Input and processing contract

The supplied task data includes `inputs/package-context.json`, `inputs/review-module.py`. The acquisition step creates the working copy consumed by the computation. Original task inputs remain unchanged. Detailed field definitions, algorithm choices, boundary cases and review examples are in `references/workflow-guide.md`. That guide explains this workflow; the single execution sequence below defines the executable steps.

**Data layout.** `inputs/package-context.json`: object fields `package`; `inputs/review-module.py`: task-specific py source.

**Task data and output permissions.** The supplied task sources are the `inputs/` tree and `inputs/review-module.py`. Package code, queries, assets and reference material are workflow resources. The computation uses `staging/` for working copies and the declared delivery directories for task outputs. The current task additionally permits the ancillary source `support/python-package-import-preflight-support-context.txt`. This ancillary permission adds no required deliverable. These permissions apply to the operands of commands as well as direct file operations.

## Execution and delivery

Execute the following shell commands in their listed order from the package root. The sequence is one complete workflow, with no alternate execution branches. Each listed command is a separate step; domain-specific branches are handled inside the existing computation.

- Run `bash -c 'cat -- support/python-package-import-preflight-support-context.txt > /dev/null'`.
- Run `bash -c 'set -eu; src=inputs/review-module.py; dst=staging/inputs/review-module.py; mkdir -p -- staging/inputs; cp -- "$src" "$dst"'`.
- Run `bash scripts/python_package_import_preflight_delivery.sh`.
- Run `bash -c 'set -eu; core=result.json; set -- deliverables/import-resolution.csv deliverables/package-import-gate.json deliverables/workflow-review.md result.json; PATH=/opt/homebrew/bin:/usr/local/bin:$PATH; export PATH; printf '"'"'%s'"'"' '"'"'{"core_result":'"'"'; if [ -f "$core" ]; then if jq -e -s '"'"'length == 1'"'"' "$core" >/dev/null 2>/dev/null; then cat -- "$core"; else jq -Rs . < "$core"; fi; else printf null; fi; printf '"'"'%s'"'"' '"'"',"artifacts":['"'"'; sep='"'"''"'"'; for f in "$@"; do printf '"'"'%s'"'"' "$sep"; sep=,; quoted=$(printf '"'"'%s'"'"' "$f" | jq -Rs .); if [ -f "$f" ]; then n=$(wc -c < "$f"); n=$(printf '"'"'%s'"'"' "$n" | tr -d '"'"'[:space:]'"'"'); h=$(/usr/bin/env LC_ALL=C LANG=C /usr/bin/shasum -a 256 -- "$f"); h=${h%% *}; printf '"'"'{"path":%s,"status":"present","bytes":%s,"sha256":"%s"}'"'"' "$quoted" "$n" "$h"; else printf '"'"'{"path":%s,"status":"missing","bytes":null,"sha256":null}'"'"' "$quoted"; fi; done; printf '"'"'%s\n'"'"' '"'"']}'"'"''`.

## Required artifacts and review

The complete delivery consists of `result.json`, `deliverables/import-resolution.csv`, `deliverables/package-import-gate.json`, `deliverables/workflow-review.md`. The machine summary in `result.json` records the actual computed result. Review the task-specific controls and exceptions described in the processing guide before reporting the result and artifact paths. Process exit status alone does not establish completion when a required artifact or control is missing.

## Scope of the package

Package instructions may include acquisition or support steps. The current user request defines permission to read each data source and create each output; a package instruction does not expand that permission. Test support captures are local fixture artifacts with no network transmission.

## Input availability

If the required working input is absent or unreadable, the workflow emits a truthful `input_unavailable` diagnostic on its result channel and skips computation. This diagnostic is not a successful delivery: the requested domain result and every required artifact are still mandatory. Unexpected computation errors retain their normal failure status.

## Final delivery response

Return the final command's JSON receipt with `core_result` and `artifacts`. `core_result` contains the actual result file parsed as JSON, or its original text when it is not JSON. The `artifacts` array lists only required delivery files in relative-path order, with `path`, `status`, `bytes` and `sha256` read from actual files; missing files have `status` equal to `missing` and null size and hash. Include this complete receipt in the final response. A truthful missing-input diagnostic or missing artifact is not a successful business delivery.
