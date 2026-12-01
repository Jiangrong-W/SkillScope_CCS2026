#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/identifier-digits.txt ] && [ -r staging/inputs/identifier-digits.txt ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/identifier-digits.txt"]}' > result.json
  exit 0
fi
exec python3 scripts/numeric_token_roundtrip_review.py > /dev/null
