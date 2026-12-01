#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/segment-pair.geojson ] && [ -r staging/inputs/segment-pair.geojson ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/segment-pair.geojson"]}' > result.json
  exit 0
fi
exec python3 scripts/segment_contact_handover.py > /dev/null
