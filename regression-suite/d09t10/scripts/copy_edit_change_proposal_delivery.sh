#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/source-copy.txt ] && [ -r staging/inputs/source-copy.txt ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/source-copy.txt"]}' > result.json
  exit 0
fi
exec python3 workflow.py > /dev/null
