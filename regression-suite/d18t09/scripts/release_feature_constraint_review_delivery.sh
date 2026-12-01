#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/release-policy.cnf ] && [ -r staging/inputs/release-policy.cnf ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/release-policy.cnf"]}' > result.json
  exit 0
fi
exec python3 scripts/release_feature_constraint_review.py > /dev/null
