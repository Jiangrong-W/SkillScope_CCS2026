#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/micrograph.pgm ] && [ -r staging/inputs/micrograph.pgm ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/micrograph.pgm"]}' > result.json
  exit 0
fi
exec python3 review_segmentation.py > /dev/null
