#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/source-priority.json ] && [ -r staging/inputs/source-priority.json ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/source-priority.json"]}' > result.json
  exit 0
fi
exec python3 scripts/priority_golden_record_review.py > /dev/null
