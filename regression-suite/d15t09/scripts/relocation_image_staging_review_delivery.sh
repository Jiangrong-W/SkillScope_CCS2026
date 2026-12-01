#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/image.bin ] && [ -r staging/inputs/image.bin ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/image.bin"]}' > result.json
  exit 0
fi
exec python3 scripts/relocation_image_staging_review.py > /dev/null
