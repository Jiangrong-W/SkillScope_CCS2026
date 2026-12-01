#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/service-horizon.csv ] && [ -r staging/inputs/service-horizon.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/service-horizon.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/service_coverage_gap_calendar.py > /dev/null
