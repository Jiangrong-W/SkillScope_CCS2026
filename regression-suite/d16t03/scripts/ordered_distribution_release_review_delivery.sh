#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/group-values.csv ] && [ -r staging/inputs/group-values.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/group-values.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/ordered_distribution_release_review.py > /dev/null
