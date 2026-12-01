#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/observed-events.ndjson ] && [ -r staging/inputs/observed-events.ndjson ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/observed-events.ndjson"]}' > result.json
  exit 0
fi
exec python3 scripts/event_window_allocation.py > /dev/null
