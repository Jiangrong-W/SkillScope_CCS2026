#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/delivery-events.ndjson ] && [ -r staging/inputs/delivery-events.ndjson ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/delivery-events.ndjson"]}' > result.json
  exit 0
fi
exec python3 scripts/artifact_chain_checkpoint_handover.py > /dev/null
