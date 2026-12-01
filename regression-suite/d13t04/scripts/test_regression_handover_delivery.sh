#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/current.csv ] && [ -r staging/inputs/current.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/current.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/test_regression_handover.py > /dev/null
