#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/print-gray.pgm ] && [ -r staging/inputs/print-gray.pgm ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/print-gray.pgm"]}' > result.json
  exit 0
fi
exec python3 proof_monochrome.py > /dev/null
