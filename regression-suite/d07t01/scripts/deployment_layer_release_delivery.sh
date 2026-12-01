#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/release-plan.json ] && [ -r staging/inputs/release-plan.json ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/release-plan.json"]}' > result.json
  exit 0
fi
exec python3 config_release.py > /dev/null
