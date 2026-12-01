#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/local-event-clocks.csv ] && [ -r staging/inputs/local-event-clocks.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/local-event-clocks.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/offset_clock_canonicalization.py > /dev/null
