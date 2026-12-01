#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/snippet.html ] && [ -r staging/inputs/snippet.html ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/snippet.html"]}' > result.json
  exit 0
fi
exec python3 workflow.py > /dev/null
