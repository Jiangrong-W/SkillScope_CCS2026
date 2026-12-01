#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/products.csv ] && [ -r staging/inputs/products.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/products.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/bounded_production_plan_review.py > /dev/null
