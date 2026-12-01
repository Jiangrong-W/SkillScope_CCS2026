#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/deletion-request.json ] && [ -r staging/inputs/deletion-request.json ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/deletion-request.json"]}' > result.json
  exit 0
fi
exec python3 deletion_rehearsal.py > /dev/null
