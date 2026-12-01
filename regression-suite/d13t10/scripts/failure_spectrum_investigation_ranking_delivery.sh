#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/coverage-spectrum.csv ] && [ -r staging/inputs/coverage-spectrum.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/coverage-spectrum.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/failure_spectrum_investigation_ranking.py > /dev/null
