#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/dispatch-costs.csv ] && [ -r staging/inputs/dispatch-costs.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/dispatch-costs.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/service_bay_dispatch_review.py > /dev/null
