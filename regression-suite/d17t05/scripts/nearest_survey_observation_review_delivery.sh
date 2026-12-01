#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/observations.csv ] && [ -r staging/inputs/observations.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/observations.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/nearest_survey_observation_review.py > /dev/null
