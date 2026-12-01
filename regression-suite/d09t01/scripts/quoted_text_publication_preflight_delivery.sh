#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/submission.txt ] && [ -r staging/inputs/submission.txt ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/submission.txt"]}' > result.json
  exit 0
fi
exec python3 text_preflight.py > /dev/null
