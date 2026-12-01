#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/transmission-log.csv ] && [ -r staging/inputs/transmission-log.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/transmission-log.csv"]}' > result.json
  exit 0
fi
exec python3 diagnose_sender.py > /dev/null
