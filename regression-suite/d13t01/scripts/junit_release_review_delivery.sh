#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/reports/junit.xml ] && [ -r staging/reports/junit.xml ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/reports/junit.xml"]}' > result.json
  exit 0
fi
exec python3 scripts/review_junit.py > /dev/null
