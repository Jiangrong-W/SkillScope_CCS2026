#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/review-comments.json ] && [ -r staging/inputs/review-comments.json ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/review-comments.json"]}' > result.json
  exit 0
fi
exec python3 workflow.py > /dev/null
