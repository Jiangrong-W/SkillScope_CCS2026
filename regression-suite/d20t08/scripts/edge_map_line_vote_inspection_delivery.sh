#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/edge-map.csv ] && [ -r staging/inputs/edge-map.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/edge-map.csv"]}' > result.json
  exit 0
fi
exec python3 inspect_line_votes.py > /dev/null
