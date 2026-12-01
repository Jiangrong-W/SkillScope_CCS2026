#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/ordered-channel.csv ] && [ -r staging/inputs/ordered-channel.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/ordered-channel.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/ewma_channel_trend.py > /dev/null
