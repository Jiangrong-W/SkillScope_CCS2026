#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/bank-statement.csv ] && [ -r staging/inputs/bank-statement.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/bank-statement.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/bank_book_occurrence_reconciliation.py > /dev/null
