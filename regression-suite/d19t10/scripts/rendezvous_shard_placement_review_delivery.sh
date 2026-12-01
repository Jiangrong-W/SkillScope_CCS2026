#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/object-keys.txt ] && [ -r staging/inputs/object-keys.txt ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/object-keys.txt"]}' > result.json
  exit 0
fi
exec python3 plan_shard_placement.py > /dev/null
