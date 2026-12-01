#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/test-run.tap ] && [ -r staging/inputs/test-run.tap ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/test-run.tap"]}' > result.json
  exit 0
fi
exec python3 scripts/tap_stream_integrity_review.py > /dev/null
