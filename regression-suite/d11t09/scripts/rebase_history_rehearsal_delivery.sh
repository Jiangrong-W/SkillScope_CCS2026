#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/rebase-todo.txt ] && [ -r staging/inputs/rebase-todo.txt ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/rebase-todo.txt"]}' > result.json
  exit 0
fi
exec python3 workflow.py > /dev/null
