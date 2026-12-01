#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/study-values.csv ] && [ -r staging/inputs/study-values.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/study-values.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/resample_interval_workpaper.py > /dev/null
