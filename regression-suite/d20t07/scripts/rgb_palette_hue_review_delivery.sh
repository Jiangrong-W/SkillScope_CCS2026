#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/palette.csv ] && [ -r staging/inputs/palette.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/palette.csv"]}' > result.json
  exit 0
fi
exec python3 review_palette.py > /dev/null
