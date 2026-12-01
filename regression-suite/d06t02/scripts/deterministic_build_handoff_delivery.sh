#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/build-dependencies.tsv ] && [ -r staging/inputs/build-dependencies.tsv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/build-dependencies.tsv"]}' > result.json
  exit 0
fi
exec python3 scripts/build_handoff.py > /dev/null
