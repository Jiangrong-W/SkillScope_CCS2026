#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/artifact.bin ] && [ -r staging/inputs/artifact.bin ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/artifact.bin"]}' > result.json
  exit 0
fi
exec python3 scripts/verify_delivery.py > /dev/null
