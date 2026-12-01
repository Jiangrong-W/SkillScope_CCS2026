#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/mutants.csv ] && [ -r staging/inputs/mutants.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/mutants.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/mutation_survivor_review.py > /dev/null
