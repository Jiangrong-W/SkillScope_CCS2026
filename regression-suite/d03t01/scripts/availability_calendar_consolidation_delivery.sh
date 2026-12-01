#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/availability-windows.csv ] && [ -r staging/inputs/availability-windows.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/availability-windows.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/availability_calendar_consolidation.py > /dev/null
