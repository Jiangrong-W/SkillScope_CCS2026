#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/launcher-command.txt ] && [ -r staging/inputs/launcher-command.txt ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/launcher-command.txt"]}' > result.json
  exit 0
fi
exec python3 workflow.py > /dev/null
