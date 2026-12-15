# JMS-GRH-17000000 — CERT-1Sx to CERT-10Sx
Research attribution: JShackleford. Domain [1e21,1e22]. Milestone labels are not counts of operations.

## Evidence scope
The 19 parent manifest entries and two parent verifier replays passed. New direct scan [41e9,42e9] completed 1000 blocks and 1000 rational log comparisons. Initial invocation rejected the requested interval because the inherited compiled endpoint guard was not updated; corrected guard and integer square-root limit, reran the entire scan. Separate quotient sieve confirms pi(42e9)=1793798703. Targeted final block UBSan replay matches. The continuous error bound depends on the inherited starting enclosure. Two integer root-count algorithms agree on 103 distinct roots (72 exponent categories); 52 shared parent roots agree. Five 100000-coordinate windows match SymPy, using deterministic 12-base Miller–Rabin within the Sorenson–Webster limit (https://arxiv.org/abs/1509.00864). SymPy above 2^64 is supporting evidence, not an independent deterministic proof.

## External dependencies
Johnston Prop. 3.1 (https://doi.org/10.1007/s11139-022-00616-x) supplies finite psi, Pi and pi estimates through 2.169e25; Buethe (https://arxiv.org/abs/1511.02032) supplies the inherited stronger 0.94 sqrt(t) estimate through 1e19. Published pi(1e22)=201467286689315906290 is sourced from https://mathworld.wolfram.com/PrimeCountingFunction.html. Full cumulative counts above 1Q are not independently recomputed by this package.

## JS-CMI-001: concavity midpoint integral majorant
In the weighted Abel error integral J(a,b)=integral_a^b E(t)/(t log(t)^2) dt, the Johnston bound gives |J| <= (1/(4*pi))*integral_sqrt(a)^sqrt(b) f(v) dv, with f(v)=1-3/(2 log v). f'(v)=3/(2 v log(v)^2)>0 and f''(v)=-3(log(v)+2)/(2 v^2 log(v)^3)<0 for v>1. Jensen's inequality gives a midpoint upper bound on each panel, which is never worse than its right-endpoint bound in exact arithmetic. Enclose the midpoint and length from above by integer root bounds and evaluate log with directed rational arithmetic. The implementation intersects this estimate with the original panel upper bound. The sum uses 128 panels and is applied to the weighted anchor calibration and bidirectional propagation. No independent infinite-domain premise is established.

## Rational enclosure and finite Mellin segment
The logarithmic integral uses 400 positive Ei series terms and 44 log terms with lattice 1e36, Euler constant harmonic enclosure, Machin pi, and exact fractions. Published 1e21 and 1e22 counts are anchors, but the target's own exact count is skipped in the direct anchor propagation loop. Validation at these endpoints is not a genuinely held-out check: their counts may influence the other anchor indirectly via the shared theorem; in fact the two anchor calibrations use B separately. Intermediate coordinates 2e21,5e21,7e21 are enclosures, not local exact counts. The finite Mellin bounds at sigma=1/2,3/4,1 are evaluated with directed rational arithmetic. They give no convergence guarantee for the remaining infinite tail.

## Reproduction
Python 3 with assertions, SymPy, C++17.
```
sha256sum -c SHA256SUMS
g++ -O3 -std=c++17 scan.cpp -o /tmp/scan10sx
/tmp/scan10sx 41000000000 42000000000 | cmp - shard41.csv
python combine.py | cmp - results.json
g++ -O3 -std=c++17 quotient.cpp -o /tmp/quotient10sx
/tmp/quotient10sx 42000000000 | cmp - count42.csv
g++ -O3 -std=c++17 count_fast.cpp -o /tmp/lehmer10sx
python powers.py /tmp/lehmer10sx /tmp/quotient10sx | cmp - powers.json
python local.py | cmp - local.json
python analytic.py | cmp - analytic.json
```
No new zeta-zero exclusion, infinite-domain proof, exhaustive sextillion scan, Lean or CI verification. Selected endpoints, windows, 128 panels, precision and method are research-design decisions.
