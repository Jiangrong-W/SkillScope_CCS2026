#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/stat-export.csv ] && [ -r staging/inputs/stat-export.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/stat-export.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/hardlink_aware_storage_handover.py > /dev/null
