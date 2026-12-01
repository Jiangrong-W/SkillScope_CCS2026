#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/signal.csv ] && [ -r staging/inputs/signal.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/signal.csv"]}' > result.json
  exit 0
fi
exec python3 review_filter_response.py > /dev/null
