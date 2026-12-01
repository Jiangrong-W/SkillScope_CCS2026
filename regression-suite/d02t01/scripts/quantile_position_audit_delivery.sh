#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/measurement-samples.csv ] && [ -r staging/inputs/measurement-samples.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/measurement-samples.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/quantile_position_audit.py > /dev/null
