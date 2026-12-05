#!/bin/bash
set -euo pipefail
run() { ./multi grid1024.txt grid1280.txt 79980 "$1" "$2" 80000 16 "@part$3" > "replay$3.log"; cmp "part$3.log" "replay$3.log"; }
run 79985 94999 0 & p0=$!
run 95000 109999 1 & p1=$!
run 110000 124999 2 & p2=$!
run 125000 139998 3 & p3=$!
wait $p0; wait $p1; wait $p2; wait $p3
for i in {0..3}; do cat replay$i.log; done
