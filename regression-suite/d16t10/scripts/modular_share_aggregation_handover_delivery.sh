#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/share-matrix.csv ] && [ -r staging/inputs/share-matrix.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/share-matrix.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/modular_share_aggregation_handover.py > /dev/null
