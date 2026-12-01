#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/hierarchy-contributions.ndjson ] && [ -r staging/inputs/hierarchy-contributions.ndjson ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/hierarchy-contributions.ndjson"]}' > result.json
  exit 0
fi
exec python3 scripts/hierarchical_subtotal_close.py > /dev/null
