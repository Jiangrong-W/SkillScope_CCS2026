#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/request-arrivals.csv ] && [ -r staging/inputs/request-arrivals.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/request-arrivals.csv"]}' > result.json
  exit 0
fi
exec python3 replay_rate_policy.py > /dev/null
