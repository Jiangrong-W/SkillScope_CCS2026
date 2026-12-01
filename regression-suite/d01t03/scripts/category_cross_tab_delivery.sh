#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/contributions.csv ] && [ -r staging/inputs/contributions.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/contributions.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/category_cross_tab.py > /dev/null
