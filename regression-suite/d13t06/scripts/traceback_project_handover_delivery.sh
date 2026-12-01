#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/failure-traceback.txt ] && [ -r staging/inputs/failure-traceback.txt ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/failure-traceback.txt"]}' > result.json
  exit 0
fi
exec python3 scripts/traceback_project_handover.py > /dev/null
