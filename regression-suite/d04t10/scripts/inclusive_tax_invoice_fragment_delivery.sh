#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/inclusive-invoice.csv ] && [ -r staging/inputs/inclusive-invoice.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/inclusive-invoice.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/inclusive_tax_invoice_fragment.py > /dev/null
