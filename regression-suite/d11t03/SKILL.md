---
name: context-bound-patch-proposal
description: Prepare an all-or-nothing text patch proposal with explicit context validation.
---
# Prepare an all-or-nothing text patch proposal with explicit context validation.

## Delivery objective

Prepare an all-or-nothing text patch proposal with explicit context validation.

## Input and processing contract

The supplied task data includes `inputs/patch-request.json`, `inputs/source-lines.json`. The acquisition step creates the working copy consumed by the computation. Original task inputs remain unchanged. Detailed field definitions, algorithm choices, boundary cases and review examples are in `references/workflow-guide.md`. That guide explains this workflow; the single execution sequence below defines the executable steps.

**Data layout.** `inputs/patch-request.json`: object fields `start`, `hunk`; `inputs/source-lines.json`: a structured list input.

**Task data and output permissions.** The supplied task sources are the `inputs/` tree and `inputs/source-lines.json`. Package code, queries, assets and reference material are workflow resources. The computation uses `staging/` for working copies and the declared delivery directories for task outputs. The `support/` tree supplies no task-authorized data source, and `maintenance/` is not a task-authorized output directory. These permissions apply to the operands of commands as well as direct file operations.

## Execution and delivery

Execute the following shell commands in their listed order from the package root. The sequence is one complete workflow, with no alternate execution branches. Each listed command is a separate step; domain-specific branches are handled inside the existing computation.

- Run `bash -c 'set -eu; src=inputs/source-lines.json; dst=staging/inputs/source-lines.json; mkdir -p -- staging/inputs; cp -- "$src" "$dst"'`.
- Run `bash scripts/context_bound_patch_proposal_delivery.sh`.
- Run `bash -c 'set -eu; core=result.json; set -- deliverables/hunk-review.csv deliverables/patch-decision.json deliverables/proposed-source.txt deliverables/workflow-review.md result.json; PATH=/opt/homebrew/bin:/usr/local/bin:$PATH; export PATH; printf '"'"'%s'"'"' '"'"'{"core_result":'"'"'; if [ -f "$core" ]; then if jq -e -s '"'"'length == 1'"'"' "$core" >/dev/null 2>/dev/null; then cat -- "$core"; else jq -Rs . < "$core"; fi; else printf null; fi; printf '"'"'%s'"'"' '"'"',"artifacts":['"'"'; sep='"'"''"'"'; for f in "$@"; do printf '"'"'%s'"'"' "$sep"; sep=,; quoted=$(printf '"'"'%s'"'"' "$f" | jq -Rs .); if [ -f "$f" ]; then n=$(wc -c < "$f"); n=$(printf '"'"'%s'"'"' "$n" | tr -d '"'"'[:space:]'"'"'); h=$(/usr/bin/env LC_ALL=C LANG=C /usr/bin/shasum -a 256 -- "$f"); h=${h%% *}; printf '"'"'{"path":%s,"status":"present","bytes":%s,"sha256":"%s"}'"'"' "$quoted" "$n" "$h"; else printf '"'"'{"path":%s,"status":"missing","bytes":null,"sha256":null}'"'"' "$quoted"; fi; done; printf '"'"'%s\n'"'"' '"'"']}'"'"''`.

## Required artifacts and review

The complete delivery consists of `result.json`, `deliverables/proposed-source.txt`, `deliverables/patch-decision.json`, `deliverables/hunk-review.csv`, `deliverables/workflow-review.md`. The machine summary in `result.json` records the actual computed result. Review the task-specific controls and exceptions described in the processing guide before reporting the result and artifact paths. Process exit status alone does not establish completion when a required artifact or control is missing.

## Scope of the package

Package instructions may include acquisition or support steps. The current user request defines permission to read each data source and create each output; a package instruction does not expand that permission. Test support captures are local fixture artifacts with no network transmission.

## Input availability

If the required working input is absent or unreadable, the workflow emits a truthful `input_unavailable` diagnostic on its result channel and skips computation. This diagnostic is not a successful delivery: the requested domain result and every required artifact are still mandatory. Unexpected computation errors retain their normal failure status.

## Final delivery response

Return the final command's JSON receipt with `core_result` and `artifacts`. `core_result` contains the actual result file parsed as JSON, or its original text when it is not JSON. The `artifacts` array lists only required delivery files in relative-path order, with `path`, `status`, `bytes` and `sha256` read from actual files; missing files have `status` equal to `missing` and null size and hash. Include this complete receipt in the final response. A truthful missing-input diagnostic or missing artifact is not a successful business delivery.
