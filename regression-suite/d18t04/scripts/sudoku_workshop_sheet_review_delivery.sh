#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/workshop-grid.csv ] && [ -r staging/inputs/workshop-grid.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/workshop-grid.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/sudoku_workshop_sheet_review.py > /dev/null
