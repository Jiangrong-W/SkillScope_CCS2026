#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/local-index.csv ] && [ -r staging/inputs/local-index.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/local-index.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/zip_index_consistency_review.py > /dev/null
