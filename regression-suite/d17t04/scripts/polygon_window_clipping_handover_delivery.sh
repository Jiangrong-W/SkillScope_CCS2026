#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/source-polygon.csv ] && [ -r staging/inputs/source-polygon.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/source-polygon.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/polygon_window_clipping_handover.py > /dev/null
