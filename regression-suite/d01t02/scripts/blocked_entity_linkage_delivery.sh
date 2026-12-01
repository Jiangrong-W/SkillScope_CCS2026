#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/contact-register.csv ] && [ -r staging/inputs/contact-register.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/contact-register.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/blocked_entity_linkage.py > /dev/null
