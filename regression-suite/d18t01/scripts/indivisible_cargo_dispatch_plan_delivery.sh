#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/cargo.csv ] && [ -r staging/inputs/cargo.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/cargo.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/plan_dispatch.py > /dev/null
