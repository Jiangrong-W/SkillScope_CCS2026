#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/document.xml ] && [ -r staging/inputs/document.xml ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/document.xml"]}' > result.json
  exit 0
fi
exec python3 workflow.py > /dev/null
