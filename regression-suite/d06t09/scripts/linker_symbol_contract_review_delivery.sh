#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/object-symbol-register.json ] && [ -r staging/inputs/object-symbol-register.json ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/object-symbol-register.json"]}' > result.json
  exit 0
fi
exec python3 workflow.py > /dev/null
