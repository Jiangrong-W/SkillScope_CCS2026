#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/scenario-income.csv ] && [ -r staging/inputs/scenario-income.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/scenario-income.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/scenario_bracket_tax_workpaper.py > /dev/null
