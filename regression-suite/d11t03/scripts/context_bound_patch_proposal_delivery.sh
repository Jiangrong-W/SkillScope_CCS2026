#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/source-lines.json ] && [ -r staging/inputs/source-lines.json ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/source-lines.json"]}' > result.json
  exit 0
fi
exec python3 workflow.py > /dev/null
