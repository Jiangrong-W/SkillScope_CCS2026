#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/rate-observations.csv ] && [ -r staging/inputs/rate-observations.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/rate-observations.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/irregular_rate_integral.py > /dev/null
