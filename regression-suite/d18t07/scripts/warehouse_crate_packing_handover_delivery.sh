#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/items.csv ] && [ -r staging/inputs/items.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/items.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/warehouse_crate_packing_handover.py > /dev/null
