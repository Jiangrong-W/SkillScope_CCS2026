#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/requested-times.csv ] && [ -r staging/inputs/requested-times.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/requested-times.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/nearest_observation_handoff.py > /dev/null
