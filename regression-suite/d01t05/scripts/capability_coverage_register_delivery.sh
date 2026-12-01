#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/capability-evidence.ndjson ] && [ -r staging/inputs/capability-evidence.ndjson ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/capability-evidence.ndjson"]}' > result.json
  exit 0
fi
exec python3 scripts/capability_coverage_register.py > /dev/null
