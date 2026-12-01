#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/billing-cycle.csv ] && [ -r staging/inputs/billing-cycle.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/billing-cycle.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/monthly_billing_calendar.py > /dev/null
