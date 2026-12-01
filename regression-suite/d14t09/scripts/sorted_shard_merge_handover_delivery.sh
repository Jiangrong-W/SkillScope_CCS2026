#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/shard-register.csv ] && [ -r staging/inputs/shard-register.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/shard-register.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/sorted_shard_merge_handover.py > /dev/null
