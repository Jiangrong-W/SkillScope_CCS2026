#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/file-register.csv ] && [ -r staging/inputs/file-register.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/file-register.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/duplicate_review.py > /dev/null
