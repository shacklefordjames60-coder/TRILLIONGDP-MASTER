#!/usr/bin/env bash
set -euo pipefail
if [[ $# != 3 ]]; then echo 'usage: replay-export.sh CHECKER CHALLENGE.ndjson SOLUTION.ndjson' >&2; exit 3; fi
checker=$1; challenge=$2; solution=$3
check() { local expected=$1 path=$2 actual; actual=$(sha256sum -- "$path"); test "${actual%% *}" = "$expected"; printf '%s  %s\n' "$expected" "$path"; }
check 20eb99a04b40f6afe1b44931e7ee82b15208542517dc588ace9634acffc41694 "$challenge"
check ab7b4223b9bd748a1aa68bdb63afb6d6264121fc834aadba7ba3d3796c32115b "$solution"
sha256sum -- "$checker"
echo "Checker source pin: con-ron 3f22699b8fd370f97fa9a784f7df7c5decf8e100 (obtain and build separately)"
ulimit -c 0
timeout 1000 "$checker" --verified --jobs=7 --progress=25000 --compare "$challenge" "$solution"
