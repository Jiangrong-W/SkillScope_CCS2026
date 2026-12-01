#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/sites.csv ] && [ -r staging/inputs/sites.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/sites.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/nearest_site_grid_assignment_review.py > /dev/null
