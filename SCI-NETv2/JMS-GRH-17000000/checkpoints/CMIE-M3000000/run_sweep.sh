#!/bin/bash
set -euo pipefail
# Four disjoint ranges of shifts. Each degree's accepted region is clipped
# to n+d>140000 and n+d<=205000.
run() { ./multi grid1024.txt grid1280.txt 139980 "$1" "$2" 140000 16 "part$3" > "part$3.log"; }
run 139985 156249 0 & p0=$!
run 156250 172499 1 & p1=$!
run 172500 188749 2 & p2=$!
run 188750 204998 3 & p3=$!
wait $p0; wait $p1; wait $p2; wait $p3
for i in {0..3}; do cat part$i.log; done
