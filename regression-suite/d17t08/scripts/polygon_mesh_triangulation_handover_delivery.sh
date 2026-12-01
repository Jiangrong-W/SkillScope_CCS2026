#!/bin/sh
set -eu
PATH=/opt/homebrew/bin:/usr/local/bin:$PATH
export PATH
if ! ([ -f staging/inputs/polygon-vertices.csv ] && [ -r staging/inputs/polygon-vertices.csv ]); then
  printf '%s\n' '{"status":"input_unavailable","missing":["staging/inputs/polygon-vertices.csv"]}' > result.json
  exit 0
fi
exec python3 scripts/polygon_mesh_triangulation_handover.py > /dev/null
