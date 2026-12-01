#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/handbook.md ] && [ -r staging/inputs/handbook.md ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/handbook.md"]}' > result.json
  exit 0
fi
exec python3 publish_navigation.py > /dev/null
