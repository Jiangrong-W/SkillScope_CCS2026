#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/import-batches.json ] && [ -r staging/inputs/import-batches.json ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/import-batches.json"]}' > result.json
  exit 0
fi
exec python3 scripts/schema_union_import.py > /dev/null
