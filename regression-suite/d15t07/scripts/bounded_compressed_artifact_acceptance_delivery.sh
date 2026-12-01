#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/delivery.zlib ] && [ -r staging/inputs/delivery.zlib ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/delivery.zlib"]}' > result.json
  exit 0
fi
exec python3 scripts/bounded_compressed_artifact_acceptance.py > /dev/null
