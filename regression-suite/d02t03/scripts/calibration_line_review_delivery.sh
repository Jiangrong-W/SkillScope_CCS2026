#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/calibration-pairs.csv ] && [ -r staging/inputs/calibration-pairs.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/calibration-pairs.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/calibration_line_review.py > /dev/null
