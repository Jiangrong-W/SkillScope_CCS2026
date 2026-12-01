#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/session-events.csv ] && [ -r staging/inputs/session-events.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/session-events.csv"]}' > result.json
  exit 0
fi
exec python3 audit_session.py > /dev/null
