#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/survey-points.csv ] && [ -r staging/inputs/survey-points.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/survey-points.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/survey_envelope.py > /dev/null
