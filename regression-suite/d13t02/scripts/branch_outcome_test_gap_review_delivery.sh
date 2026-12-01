#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/branch-catalog.txt ] && [ -r staging/inputs/branch-catalog.txt ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/branch-catalog.txt"]}' > result.json
  exit 0
fi
exec python3 scripts/branch_outcome_test_gap_review.py > /dev/null
