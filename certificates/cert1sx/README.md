# JMS-GRH-17000000 — CERT-200Qi to CERT-1Sx
Research attribution: JShackleford. Domain [2e20,1e21]. Checkpoint labels are not counts of operations.

## Scope
The 19 parent manifest entries passed and both parent Python verifiers reproduced exactly. The 40B–41B scan completed 1000 blocks with 40,942,651 new primes, 202 higher powers and 1000 rational logarithm comparisons. Separate quotient sieve confirms pi(41e9)=1752898084. Targeted final block UBSan replay matches. This relies on the inherited starting enclosure. Two root-count algorithms agree on 97 distinct roots (68 exponent categories), including 49 common roots with the parent. The increment in higher prime powers is 733945488. Five 100000-coordinate primality windows match SymPy; deterministic Miller–Rabin is justified below 318665857834031151167461 by Sorenson–Webster (https://arxiv.org/abs/1509.00864). SymPy above 2^64 is a supporting comparison rather than a second deterministic proof.

## External dependencies
Büthe (https://arxiv.org/abs/1511.02032) supplies |psi(t)-t|<=0.94 sqrt(t) through 1e19; Johnston Prop. 3.1 (https://doi.org/10.1007/s11139-022-00616-x) supplies |psi(t)-t|<sqrt(t)log(t)(log(t)-3)/(8*pi), and weighted/unweighted prime count bounds |Pi(t)-li(t)|, |pi(t)-li(t)|<sqrt(t)log(t)/(8*pi), within 2.169e25. The code checks the domain and sufficient zero-height condition. No new zeta-zero verification. Reference cumulative counts are from https://oeis.org/A080129 and https://oeis.org/A006880. Exact reference counts at 1e18,1e19,2e20,1e21 are used as anchors; 3e20,5e20,7e20 are held out until validation (qualification.json).

## JS-PWI-001: partitioned weighted integral
Let E(t)=psi(t)-t, e(t)=E(t)/log(t), W(t)=sum_{k>=2} pi(floor(t^(1/k)))/k, Pi(t)=pi(t)+W(t). For a<b in the partial-RH regime, Abel summation gives Pi(b)-Pi(a)-[li(b)-li(a)]=e(b)-e(a)+J(a,b), where J=integral_a^b E(t)/(t log(t)^2) dt. With integer panels [l,r], |J(l,r)| <= (1-3/log(r))*2*(sqrt(r)-sqrt(l))/(8*pi), using monotonicity of 1-3/log(t). Sum 128 panels with outward-rounded logs, integer-root bounds, Machin pi and exact fractions. Compared with a single-panel radius, the refined bounds reduce candidate populations. The li engine uses 360 terms, 44 log terms, and lattice 1e36. Absolute Euler constant enclosure is inherited harmonic bound. The new analytical and aggregation scripts replayed exactly.

## JS-BAC-001: bidirectional anchor calibration
Use the inherited e(1e19) enclosure derived from the 1e18 and 1e19 reference counts. Calibrate e(y) at y=2e20 and 1e21 via e(y)=Pi(y)-Pi(1e19)-[li(y)-li(1e19)]+e(1e19)-J(1e19,y). Intersect with the local Johnston error bound. For x different from y, infer pi(x) via Pi(x)=Pi(y)+li(x)-li(y)+e(x)-e(y)+ signed J(min(x,y),max(x,y)), with sign dependent on ordering. Absolute J is bounded by the panel sum. Intersect both anchor envelopes and inherited direct/weighted bounds; no independence assumption is required for interval intersections. The new method removes 9041954 candidate integers at 1e21 relative to inherited calibrated method, and all three held-out published counts fall within their respective intervals. These are not local exact cumulative counts. The endpoint anchor uncertainty at 1e21 spans zero; sign is not established.

## Finite Mellin segment
As in JS-FMB-002, for sigma>=1/2 bound |integral_M^Z E(t)t^(-s-1)dt| by integral_log(M)^log(Z) exp(-(sigma-1/2)u)*(u^2-3u)/(8*pi) du. Exact primitives at sigma=1/2,3/4,1 give rational upper bounds recorded in analytic.json. This does not control the infinite tail.

## Reproduction
Use Python 3 with assertions enabled, SymPy, C++17.
```
sha256sum -c SHA256SUMS
g++ -O3 -std=c++17 scan.cpp -o /tmp/scan1sx
/tmp/scan1sx 40000000000 41000000000 | cmp - shard40.csv
python combine.py | cmp - results.json
g++ -O3 -std=c++17 quotient.cpp -o /tmp/quotient1sx
/tmp/quotient1sx 41000000000 | cmp - count41.csv
g++ -O3 -std=c++17 count_fast.cpp -o /tmp/lehmer1sx
python powers.py /tmp/lehmer1sx /tmp/quotient1sx | cmp - powers.json
python local.py | cmp - local.json
python analytic.py | cmp - analytic.json
```
No independent RH/GRH proof, new zero exclusion, full sextillion scan, Lean compilation or CI verification. Selected endpoints, panel count, precision and window placement are research-design choices. Hash integrity is not proof validity.
