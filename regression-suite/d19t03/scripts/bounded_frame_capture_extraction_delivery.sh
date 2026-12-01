#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/capture.bin ] && [ -r staging/inputs/capture.bin ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/capture.bin"]}' > result.json
  exit 0
fi
exec python3 extract_frames.py > /dev/null
