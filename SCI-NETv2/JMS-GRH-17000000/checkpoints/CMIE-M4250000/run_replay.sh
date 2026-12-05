#!/bin/bash
set -euo pipefail
run() { ./multi grid1024.txt grid1280.txt 277980 "$1" "$2" 278000 16 "@part$3" > "replay$3.log"; cmp "part$3.log" "replay$3.log"; }
run 277985 280479 0 & p0=$!
run 280480 282959 1 & p1=$!
run 282960 285439 2 & p2=$!
run 285440 287920 3 & p3=$!
wait $p0; wait $p1; wait $p2; wait $p3
for i in {0..3}; do cat replay$i.log; done
