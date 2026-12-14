# JMS-GRH-17000000 — CERT-30Qi to CERT-200Qi
Research attribution: JShackleford. Mathematical domain [3e19,2e20]. Milestone labels are not counts of operations.

## Evidence scope
All 18 parent manifest entries verified; parent combine.py and analytic.py reproduced exactly. New scan [39e9,40e9] contains 1,000 million-index blocks, 40,983,169 new primes and 208 higher powers, with 1,000 rational-log comparisons. Separate quotient sieve confirms pi(40e9)=1,711,955,433. Targeted final block UBSan replay matches. New combine.py and analytic.py replay byte-identically. The full quintillion-scale domain was not scanned; no new zero exclusion or independent RH/GRH proof. The parent endpoint is a dependency. There are 11 sampled full-coordinate sieve comparisons in the new direct scan, not full cross-sieve coverage. No Lean compilation or repository publication.

97 unique root counts >=2 agree using Lehmer and quotient-sieve implementations; 66 exponent categories k=2..67; all overlapping parent roots at 10Qi and 30Qi agree. The new higher-power event count over (30Qi,200Qi] is 377425430. Five local 100,000-index windows use exact integer Miller-Rabin with the first twelve prime bases under the Sorenson–Webster limit 318665857834031151167461 (https://arxiv.org/abs/1509.00864). SymPy agrees but its probable-prime method above 2^64 is not a second proof. Local tests and root engines were not sanitizer-tested.

## Dependencies
- Büthe, https://arxiv.org/abs/1511.02032: |psi(t)-t|<=0.94 sqrt(t), for 11<t<=10^19. No extrapolation.
- Johnston, Proposition 3.1, https://doi.org/10.1007/s11139-022-00616-x: |psi(t)-t|<sqrt(t)log(t)(log(t)-3)/(8*pi) and |pi(t)-li(t)|, |Pi(t)-li(t)|<sqrt(t)log(t)/(8*pi), applicable here through 2.169e25. Pi is weighted prime-power counting. Underlying finite verified zero height 3e12 from Platt–Trudgian, https://doi.org/10.1112/blms.12460; not locally repeated. The code checks the sufficient height condition and domain.
- Published counts at 1Qi,10Qi,100Qi from https://mathworld.wolfram.com/PrimeCountingFunction.html and at 100Qi,200Qi from https://oeis.org/A080129. These are imported exact counts, not locally computed. At 30,50,150Qi the cumulative counts remain intervals.

## JS-CWA-001 — calibrated weighted anchor
Let A=10^18, B=10^19, E(t)=psi(t)-t, W(t)=sum_{k>=2} pi(floor(t^(1/k)))/k, Pi(t)=pi(t)+W(t). Use exact published counts and computed weighted prime-power counts at A and B. W(A) is inherited from the verified parent. All overlapping parent counts at B and 30Qi were checked. Define D=Pi(B)-Pi(A)-[li(B)-li(A)]. Abel summation gives

E(B)/log B = D + E(A)/log A - integral_A^B E(t)/(t log^2 t) dt.

The strong theorem implies |E(A)/log A - integral| <= 0.94 sqrt(A)/log A + 1.88(sqrt(B)-sqrt(A))/log^2 A. Intersect this with the old symmetric anchor bound |E(B)/log B|<=0.94 sqrt(B)/log B. The resulting outward interval is [-52432105,-2339606], a strictly negative anchor. In the downstream weighted Abel relation replace the old symmetric anchor radius with the calibrated asymmetric interval, intersect with direct pi and Pi bounds, and use strict integer rounding. At 30Qi, 85,797,835 more candidate integers removed relative to the parent bound. At 200Qi the calibrated interval has 50,915,691,533 candidate integers before applying the published exact reference; 1,373,848,096 fewer than the direct baseline, 85,797,834 fewer than the same inherited weighted method. This is a theorem-dependent deduction, not an independent cumulative count. All results are in analytic.json.

The li engine uses 320 positive Ei terms, exact rational geometric remainder, 44 atanh terms and directed 10^36 quantization. Euler constant is bounded by H_100000-log(100000)-1/100000 < gamma < H_100000-log(100000); Machin arctangent identity gives directed pi bounds. All li intervals have width <1e-4. Both new published endpoints lie inside calculated intervals.

## JS-FMB-002 — exact finite Mellin primitive
For M=3e19,Z=2e20, sigma>=1/2 and delta=sigma-1/2, use the Johnston bound to majorize |integral_M^Z E(t)t^(-s-1)dt| by (1/(8*pi))*integral_log(M)^log(Z) exp(-delta*u)(u^2-3u)du. For delta=0 integrate the cubic u^3/3-3u^2/2. For delta>0 use the lower-minus-upper evaluation of exp(-delta*u) [(u^2-3u)/delta+(2u-3)/delta^2+2/delta^3]. With delta=1/4 or 1/2, directed exact integer-root bounds evaluate t^(-delta). Compare against the coarse maximum-log bound; all three exact primitive envelopes improve it. These are finite integrals, not the infinite tail. Multiply by |s| for the full log-derivative contribution. No inference of zero-freeness or RH follows.

## Reproduce
Python 3 (SymPy for local.py), C++17. Use non-optimized Python mode (assertions enabled).
```
sha256sum -c SHA256SUMS
g++ -O3 -std=c++17 scan.cpp -o /tmp/scan200qi
/tmp/scan200qi 39000000000 40000000000 | cmp - shard39.csv
python combine.py | cmp - results.json
g++ -O3 -std=c++17 quotient.cpp -o /tmp/quotient200qi
/tmp/quotient200qi 40000000000 | cmp - count40.csv
g++ -O3 -std=c++17 count_fast.cpp -o /tmp/lehmer200qi
python powers.py /tmp/lehmer200qi /tmp/quotient200qi | cmp - powers.json
python local.py | cmp - local.json
python analytic.py | cmp - analytic.json
g++ -O2 -std=c++17 -fsanitize=undefined -fno-sanitize-recover=all scan.cpp -o /tmp/san200qi
/tmp/san200qi 39999000000 40000000000 | cmp - sanitizer.csv
```
Window selection, endpoint grid, precision, calibration intersection and Mellin sample exponents were selected for this phase. External theorem validity and inherited arithmetic are explicit premises; hashes prove integrity, not independent mathematical certification. Independent gates: 0/8 (inherited status; not re-adjudicated).
