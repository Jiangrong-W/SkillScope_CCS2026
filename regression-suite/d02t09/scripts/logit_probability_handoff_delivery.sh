#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/candidate-logits.csv ] && [ -r staging/inputs/candidate-logits.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/candidate-logits.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/logit_probability_handoff.py > /dev/null
