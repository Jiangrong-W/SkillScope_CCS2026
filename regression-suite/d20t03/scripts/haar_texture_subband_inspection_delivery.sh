#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/texture-grid.csv ] && [ -r staging/inputs/texture-grid.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/texture-grid.csv"]}' > result.json
  exit 0
fi
exec python3 inspect_subbands.py > /dev/null
