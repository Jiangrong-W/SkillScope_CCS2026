#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/table.md ] && [ -r staging/inputs/table.md ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/table.md"]}' > result.json
  exit 0
fi
exec python3 workflow.py > /dev/null
