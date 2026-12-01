#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/parameter-domains.json ] && [ -r staging/inputs/parameter-domains.json ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/parameter-domains.json"]}' > result.json
  exit 0
fi
exec python3 scripts/pairwise_configuration_test_backlog.py > /dev/null
