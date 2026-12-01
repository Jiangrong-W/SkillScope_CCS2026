#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/observations.ndjson ] && [ -r staging/inputs/observations.ndjson ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/observations.ndjson"]}' > result.json
  exit 0
fi
exec python3 scripts/wide_observation_normalizer.py > /dev/null
