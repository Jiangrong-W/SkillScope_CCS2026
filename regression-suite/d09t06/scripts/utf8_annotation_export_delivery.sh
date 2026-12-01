#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/annotation-text.txt ] && [ -r staging/inputs/annotation-text.txt ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/annotation-text.txt"]}' > result.json
  exit 0
fi
exec python3 workflow.py > /dev/null
