#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/payment-amounts.csv ] && [ -r staging/inputs/payment-amounts.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/payment-amounts.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/decimal_fx_payment_review.py > /dev/null
