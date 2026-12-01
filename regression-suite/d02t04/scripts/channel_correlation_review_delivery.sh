#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/channel-acquisition.csv ] && [ -r staging/inputs/channel-acquisition.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/channel-acquisition.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/channel_correlation_review.py > /dev/null
