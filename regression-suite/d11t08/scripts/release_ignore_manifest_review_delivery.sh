#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/package.gitignore ] && [ -r staging/inputs/package.gitignore ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/package.gitignore"]}' > result.json
  exit 0
fi
exec python3 workflow.py > /dev/null
