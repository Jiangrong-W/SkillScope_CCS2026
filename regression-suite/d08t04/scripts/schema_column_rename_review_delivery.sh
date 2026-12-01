#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/schema-catalog.json ] && [ -r staging/inputs/schema-catalog.json ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/schema-catalog.json"]}' > result.json
  exit 0
fi
exec python3 workflow.py > /dev/null
