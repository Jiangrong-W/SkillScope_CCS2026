#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/mechanism-steps.csv ] && [ -r staging/inputs/mechanism-steps.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/mechanism-steps.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/privacy_budget_composition_review.py > /dev/null
