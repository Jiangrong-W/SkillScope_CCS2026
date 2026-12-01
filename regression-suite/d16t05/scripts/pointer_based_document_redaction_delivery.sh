#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/document.json ] && [ -r staging/inputs/document.json ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/document.json"]}' > result.json
  exit 0
fi
exec python3 scripts/pointer_based_document_redaction.py > /dev/null
