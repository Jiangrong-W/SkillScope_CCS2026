#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/service-config.json ] && [ -r staging/inputs/service-config.json ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/service-config.json"]}' > result.json
  exit 0
fi
exec python3 workflow.py > /dev/null
