#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/sphere-dimensions.csv ] && [ -r staging/inputs/sphere-dimensions.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/sphere-dimensions.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/sphere_overlap_dimension_review.py > /dev/null
