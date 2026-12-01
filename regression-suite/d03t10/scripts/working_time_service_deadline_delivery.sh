#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/service-request.csv ] && [ -r staging/inputs/service-request.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/service-request.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/working_time_service_deadline.py > /dev/null
