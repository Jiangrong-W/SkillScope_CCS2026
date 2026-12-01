#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/service-queues.csv ] && [ -r staging/inputs/service-queues.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/service-queues.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/capped_service_budget_review.py > /dev/null
