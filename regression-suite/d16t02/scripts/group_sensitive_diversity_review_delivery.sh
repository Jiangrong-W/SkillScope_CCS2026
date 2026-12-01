#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/grouped-records.csv ] && [ -r staging/inputs/grouped-records.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/grouped-records.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/group_sensitive_diversity_review.py > /dev/null
