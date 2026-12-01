#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/identity-records.ndjson ] && [ -r staging/inputs/identity-records.ndjson ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/identity-records.ndjson"]}' > result.json
  exit 0
fi
exec python3 scripts/keyed_pseudonym_handover.py > /dev/null
