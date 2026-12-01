#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/query.sql ] && [ -r staging/inputs/query.sql ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/query.sql"]}' > result.json
  exit 0
fi
exec python3 workflow.py > /dev/null
