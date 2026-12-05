# CMIE-M12000000 — four high-order moment windows

Parent: M8000000 aggregate register and verified source commit 513eb925e572bec44f7efe400d41d57a82233854. Parent archive SHA-256 verified and 372 manifest entries rechecked. Parent historical uniqueness and count results inherited, not a fresh historical full replay.

New disjoint windows (boundary, end): (537922,604589), (604589,671256), (671256,737923), (737923,804589). For each degree d=2..16 the accepted shifts in a window are boundary+1-d through end-d, inclusive. New count 4000005, cumulative 12000017, target 12000000 exceeded by 17. All new cases passed on both grids with full saved-witness replay. No new inconclusive cases; 98543 historical inconclusive cases excluded. New interval comparisons 266751, adjacent-window comparisons 336; 2880 additional exact-Fraction sampled evaluations; 6 regression tests. See summary.json and audit.log for executed audit.

## Numerical configuration

Grid steps 1/3072 and 1/3584; cutoff U=14; mpmath interval dps=72; MPFR working precision 256 bits; polynomial coefficient interval denominator 2^384, rational witness denominator 2^32. Inherited pruning uses endpoint geometric comparisons, with explicit inflation 1+M*2^-240. Both grids share the same underlying enclosure method and backend. Numerical interval widths and hashes are recorded separately in each batch's moment-audit.json. No independent evaluator; neither RH nor Hecke-23 GRH nor universal all-degree Jensen hyperbolicity is established. Independent gates 0/8 and independently certified artifacts 0/17000000. Numerical count is not proof progress.

## Reproduction

Extract alongside CMIE-M8000000 including batch03-fine. Verify SHA256SUMS. Compile `gcc -O2 -Wall -Wextra accumulate_window.c -l:libmpfr.so.6 -lgmp -o accumulate_window` and `g++ -O3 -std=c++17 -Wall -Wextra multi.cpp -lgmpxx -lgmp -o multi`. Run `python -m unittest -v test_window test_prune`. With assertions enabled, run `python audit_extension.py` to recount all saved new records, check their scope and boundary continuity, verify moment hashes and interval comparisons, and perform sampled exact Fraction checks. To regenerate entire new sweeps and replays on a copy, run `python batch_driver.py batch01 537922 604589`, `python batch_driver.py batch02 604589 671256`, `python batch_driver.py batch03 671256 737923`, `python batch_driver.py batch04 737923 804589`. Grid text inputs are redundant and regenerate from JSON. Compiled binaries and Python caches excluded. Run `python update_register.py` after packaging to derive the versioned aggregate results register. This preserves the previous register input.

Producer selected cutoff, grids, degree range, window boundaries and partition count. A compiler warning persists in the unused legacy entry point. No attempt made to resolve the historical 98543 inconclusive identities. Large numerical archive is local unless explicitly transferred and verified remotely.
