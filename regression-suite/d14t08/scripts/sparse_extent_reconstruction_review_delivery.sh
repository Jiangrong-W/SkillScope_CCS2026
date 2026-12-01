#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/extent-manifest.csv ] && [ -r staging/inputs/extent-manifest.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/extent-manifest.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/sparse_extent_reconstruction_review.py > /dev/null
