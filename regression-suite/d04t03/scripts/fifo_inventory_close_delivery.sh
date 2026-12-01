#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/warehouse-movements.csv ] && [ -r staging/inputs/warehouse-movements.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/warehouse-movements.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/inventory_close.py > /dev/null
