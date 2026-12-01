#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/recipient-weights.csv ] && [ -r staging/inputs/recipient-weights.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/recipient-weights.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/cent_preserving_disbursement.py > /dev/null
