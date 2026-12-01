#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/archive-members.csv ] && [ -r staging/inputs/archive-members.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/archive-members.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/archive_member_extraction_review.py > /dev/null
