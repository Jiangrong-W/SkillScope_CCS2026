#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/delivery.der ] && [ -r staging/inputs/delivery.der ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/delivery.der"]}' > result.json
  exit 0
fi
exec python3 scripts/der_field_encoding_review.py > /dev/null
