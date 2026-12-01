#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/event-stream.csv ] && [ -r staging/inputs/event-stream.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/event-stream.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/session_register.py > /dev/null
