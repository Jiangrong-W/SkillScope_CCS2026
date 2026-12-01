#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/measurement.csv ] && [ -r staging/inputs/measurement.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/measurement.csv"]}' > result.json
  exit 0
fi
exec python3 spectrum_report.py > /dev/null
