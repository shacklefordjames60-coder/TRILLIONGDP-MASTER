# JMS-GRH-17000000 — CERT-07 independent reviewer handoff

**Status:** unsigned producer-side review packet; no external reviewer has accepted this work. Scope: finite Jensen hyperbolicity for the Hecke-23 eta-product sequence only. Not a proof of RH, arbitrary GRH, or regional L-function zero completeness.

## Reproduction prerequisites
Obtain `CMIE-historical-evidence-consolidated.zip` (30 original checkpoint ZIPs preserved byte-for-byte) and `CMIE-CERT01-08.zip`. Extract the original checkpoint ZIPs into a common directory; retain the original ZIP files as siblings. Extract the CERT package into the same directory. Verify every SHA-256 entry. Python 3 with mpmath, GCC/G++ with GMP and MPFR shared library (Linux LP64) required. Compile the producer and alternative engines:

```
gcc -O2 -Wall -Wextra accumulate_window.c -l:libmpfr.so.6 -lgmp -o accumulate_window
g++ -O3 -std=c++17 recovery.cpp -lgmpxx -lgmp -o recovery
g++ -O3 -std=c++17 -Wall -Wextra replay_alt.cpp -lgmpxx -lgmp -o replay_alt
python -m unittest -v test_adversarial
python prepare_recovery.py
python replay_recovery.py
python prepare_bridge.py
# replay every historical accepted witness; logs retain skips explicitly
python replay_history.py
./replay_alt bridge1024.txt bridge1280.txt 0 bridge.jobs
python decimal_moments.py
```

The refined numerical windows and recovery/bridge witnesses are included. To reproduce the fresh grids, use `python bridge_window.py GRID END START` with grid 1024 and 1280, ranges [1500,10000], [9990,30000], [29990,65542], [65522,80000]. Regenerate recovery proposals as detailed in README; verify only the archived successful witnesses. The alternative replay is not independent in authority or underlying moment data. The decimal cell-integrator is only a broad sampled cross-check. Do not treat it as narrow moment interval reproduction.

## Independent reviewer acceptance criteria
1. Verify character, completed L-function, eta/theta identity, modular evenness, entire order, coefficient normalization and exact Jensen criterion.
2. Independently derive the arithmetic enclosure method, including infinite product bounds, strip analyticity, boundary L1 estimates, trapezoid error, discrete tail, omitted-node inflation, directed rounding and MPFR ABI assumptions. Reproduce or bound all moment inputs with a separately qualified backend.
3. Validate exact endpoint conversion, coefficient intervals and sign witnesses, independently replay all accepted claims, and challenge malformed inputs, duplicated identities, and uncertainty handling. The old failures are retained as history, not deleted.
4. Independently assess the analytical tail candidates, especially the degree-13 proof and every premise it inherits. Finite evidence is not an all-degree proof.
5. Compile the Lean draft in a pinned environment; inspect theorem correspondence, dependency closure, axioms, and missing declarations. Formalizing elementary interval steps is not formalizing GRH.
6. Apply the original G0–G7 contracts, including prerequisite gates, external trust roots, scoped signed decisions, revocation and independent per-artifact acceptance. Never approve by producer assertion.

## Reviewer disposition (blank, external authority only)
- Reviewer identity and institution: __________________
- Independent scope and conflict-of-interest disclosure: __________________
- Exact archive, source, environment and policy digests: __________________
- Gate and per-claim findings: __________________
- Unresolved discrepancies: __________________
- Signed scoped decision and trust-root binding: __________________

No review has been commissioned, returned, or signed by this packet. A reviewer must be independent of the producer and its implementation agents. No self-authorization is granted.
