#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/archive-layout.txt ] && [ -r staging/inputs/archive-layout.txt ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/archive-layout.txt"]}' > result.json
  exit 0
fi
exec python3 scripts/archive_directory_layout_review.py > /dev/null
