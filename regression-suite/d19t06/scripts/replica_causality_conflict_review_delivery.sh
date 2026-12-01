#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/replica-clock-pairs.ndjson ] && [ -r staging/inputs/replica-clock-pairs.ndjson ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/replica-clock-pairs.ndjson"]}' > result.json
  exit 0
fi
exec python3 review_replica_conflicts.py > /dev/null
