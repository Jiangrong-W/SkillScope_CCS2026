#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/received-codeword.txt ] && [ -r staging/inputs/received-codeword.txt ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/received-codeword.txt"]}' > result.json
  exit 0
fi
exec python3 scripts/hamming_codeword_diagnostic.py > /dev/null
