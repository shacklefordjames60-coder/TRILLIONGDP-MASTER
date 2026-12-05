#!/bin/bash
set -euo pipefail
# Four disjoint ranges of shifts. Each degree's accepted region is clipped
# to n+d>80000 and n+d<=140000.
run() { ./multi grid1024.txt grid1280.txt 79980 "$1" "$2" 80000 16 "part$3" > "part$3.log"; }
run 79985 94999 0 & p0=$!
run 95000 109999 1 & p1=$!
run 110000 124999 2 & p2=$!
run 125000 139998 3 & p3=$!
wait $p0; wait $p1; wait $p2; wait $p3
for i in {0..3}; do cat part$i.log; done
