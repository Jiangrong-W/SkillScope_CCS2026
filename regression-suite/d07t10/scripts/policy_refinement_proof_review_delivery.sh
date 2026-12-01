#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/refinement-contract.json ] && [ -r staging/inputs/refinement-contract.json ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/refinement-contract.json"]}' > result.json
  exit 0
fi
exec python3 workflow.py > /dev/null
