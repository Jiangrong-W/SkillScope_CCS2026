#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/score-register.ndjson ] && [ -r staging/inputs/score-register.ndjson ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/score-register.ndjson"]}' > result.json
  exit 0
fi
exec python3 scripts/within_group_rank_review.py > /dev/null
