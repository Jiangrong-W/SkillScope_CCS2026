#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/artifact-register.csv ] && [ -r staging/inputs/artifact-register.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/artifact-register.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/content_addressed_artifact_pack.py > /dev/null
