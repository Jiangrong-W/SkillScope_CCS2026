#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/journal-lines.csv ] && [ -r staging/inputs/journal-lines.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/journal-lines.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/journal_balance_release_review.py > /dev/null
