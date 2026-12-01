#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/member-items.ndjson ] && [ -r staging/inputs/member-items.ndjson ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/member-items.ndjson"]}' > result.json
  exit 0
fi
exec python3 scripts/salted_membership_index_review.py > /dev/null
