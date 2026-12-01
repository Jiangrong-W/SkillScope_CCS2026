#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/readings.csv ] && [ -r staging/inputs/readings.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/readings.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/measurement_review.py > /dev/null
