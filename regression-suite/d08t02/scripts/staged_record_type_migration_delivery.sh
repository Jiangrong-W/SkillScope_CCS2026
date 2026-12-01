#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/source-records.jsonl ] && [ -r staging/inputs/source-records.jsonl ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/source-records.jsonl"]}' > result.json
  exit 0
fi
exec python3 workflow.py > /dev/null
