#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/reference.bib ] && [ -r staging/inputs/reference.bib ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/reference.bib"]}' > result.json
  exit 0
fi
exec python3 workflow.py > /dev/null
