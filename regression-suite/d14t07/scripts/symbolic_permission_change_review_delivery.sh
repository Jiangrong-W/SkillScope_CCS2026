#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/current-mode.txt ] && [ -r staging/inputs/current-mode.txt ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/current-mode.txt"]}' > result.json
  exit 0
fi
exec python3 scripts/symbolic_permission_change_review.py > /dev/null
