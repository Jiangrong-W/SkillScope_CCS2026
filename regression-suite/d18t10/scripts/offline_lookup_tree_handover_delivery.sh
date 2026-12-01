#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/lookup-frequency.csv ] && [ -r staging/inputs/lookup-frequency.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/lookup-frequency.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/offline_lookup_tree_handover.py > /dev/null
