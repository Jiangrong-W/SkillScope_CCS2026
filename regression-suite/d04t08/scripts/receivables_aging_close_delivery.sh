#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/invoice-register.csv ] && [ -r staging/inputs/invoice-register.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/invoice-register.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/receivables_aging_close.py > /dev/null
