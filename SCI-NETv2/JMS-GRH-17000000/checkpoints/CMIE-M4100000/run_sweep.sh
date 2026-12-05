#!/bin/bash
set -euo pipefail
# Four disjoint ranges of shifts. Each degree's accepted region is clipped
# to n+d>205000 and n+d<=278000.
run() { ./multi grid1024.txt grid1280.txt 204980 "$1" "$2" 205000 16 "part$3" > "part$3.log"; }
run 204985 223249 0 & p0=$!
run 223250 241499 1 & p1=$!
run 241500 259749 2 & p2=$!
run 259750 277998 3 & p3=$!
wait $p0; wait $p1; wait $p2; wait $p3
for i in {0..3}; do cat part$i.log; done
