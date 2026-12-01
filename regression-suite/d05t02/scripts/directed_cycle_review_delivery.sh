#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/directed-links.csv ] && [ -r staging/inputs/directed-links.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/directed-links.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/feedback_groups.py > /dev/null
