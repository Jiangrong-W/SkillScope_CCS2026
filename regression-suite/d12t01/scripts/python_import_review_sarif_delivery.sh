#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/review-module.py ] && [ -r staging/inputs/review-module.py ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/review-module.py"]}' > result.json
  exit 0
fi
exec python3 import_review.py > /dev/null
