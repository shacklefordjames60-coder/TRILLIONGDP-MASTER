# JMS-GRH-17000000 — CERT-10Sx to CERT-300Sx
Research attribution: JShackleford. Integer coordinate domain [10^22,3*10^23]. Milestone labels (in undecillions) are not operation counts.

## Evidence
Parent ZIP CRC and 19-entry SHA-256 manifest passed; parent combine and analytic replays passed. New direct interval [42e9,43e9] includes 1,000 completed blocks, 1,000 rational log comparisons, 40,859,364 primes and 203 higher powers. Independent quotient sieve gives pi(43e9)=1834658067. Final-block UBSan replay matches. Continuous bound depends on parent starting enclosure. Two root-count implementations agree on 91 distinct roots; 54 parent roots agree. Four 100000-coordinate windows agree with SymPy; deterministic twelve-base Miller–Rabin is justified only for n < 318665857834031151167461. SymPy is supporting probable-prime evidence at these magnitudes, not a second deterministic proof. No complete first-power count at 3e23 was computed.

## Dependencies
Johnston Proposition 3.1 (https://doi.org/10.1007/s11139-022-00616-x) supplies finite psi, weighted Pi and pi error bounds to 2.169e25. Buethe (https://arxiv.org/abs/1511.02032) supplies stronger inherited finite bounds through 1e19. Published pi(10^23)=1925320391606803968923 and pi(10^22)=201467286689315906290 from https://mathworld.wolfram.com/PrimeCountingFunction.html, also see https://github.com/kimwalisch/primecount/blob/master/doc/Records.md. Sorenson–Webster primality threshold: https://arxiv.org/abs/1509.00864. No independent RH/GRH proof.

## JS-ELB-001: exact logarithmic-integral bridge
Under Johnston's finite bound, |J(a,b)| <= (1/(4*pi))*integral_{sqrt(a)}^{sqrt(b)} [1-3/(2 log v)] dv, where J=integral E(t)/(t log(t)^2) dt. The exact majorant before rounding is [sqrt(b)-sqrt(a) - (3/2)(li(sqrt(b))-li(sqrt(a)))]/(4*pi). The integrand is positive here. Expand the v-domain to integer outward roots L=floor(sqrt(a)), U=ceil(sqrt(b)). Use a directed lower bound on li(U)-li(L), and a directed lower bound for pi. This bounds the integral from above. The 440-term positive Ei series and 44-term atanh logarithm series use rational enclosures on a 10^36 lattice; Euler constant uses harmonic bounds. At the final endpoint, compare directly against the inherited 128-panel midpoint and right-endpoint majorants. At other coordinates comparison fields labelled midpoint/right in analytic.json are placeholders equal to the single-panel bound, not actual midpoint evaluations. Anchor counts at 10^22 and 10^23 are imported, not held-out tests. The exact primitive replaces the partition approximation, but the actual signed error integral remains unknown.

## Reproduction
Python 3 with assertions enabled, SymPy and C++17:
```
sha256sum -c SHA256SUMS
g++ -O3 -std=c++17 scan.cpp -o /tmp/s300
/tmp/s300 42000000000 43000000000 | cmp - shard42.csv
python combine.py | cmp - results.json
g++ -O3 -std=c++17 quotient.cpp -o /tmp/q300
/tmp/q300 43000000000 | cmp - count43.csv
g++ -O3 -std=c++17 count_fast.cpp -o /tmp/l300
python powers.py /tmp/l300 /tmp/q300 | cmp - powers.json
python local.py | cmp - local.json
python analytic.py | cmp - analytic.json
```
No new zeta-zero exclusion, exhaustive sextillion scan, Lean or CI verification. Finite Mellin estimates do not prove infinite-domain convergence. Exact endpoint counts, local windows, 440 terms and anchors are research-design decisions. Do not extrapolate the 12-base deterministic primality theorem beyond its strict limit.
