#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/low-contrast.pgm ] && [ -r staging/inputs/low-contrast.pgm ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/low-contrast.pgm"]}' > result.json
  exit 0
fi
exec python3 equalize_contrast.py > /dev/null
