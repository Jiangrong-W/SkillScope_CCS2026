#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/footprint-points.csv ] && [ -r staging/inputs/footprint-points.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/footprint-points.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/oriented_footprint_envelope_review.py > /dev/null
