#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/packet-capture.csv ] && [ -r staging/inputs/packet-capture.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/packet-capture.csv"]}' > result.json
  exit 0
fi
exec python3 review_admissions.py > /dev/null
