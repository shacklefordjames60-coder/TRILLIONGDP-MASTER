# JMS-GRH-17000000 — Checkpoints 101–500
2027-01-01 | JShackleford project attribution | NOT_CERTIFIED
These are 400 bounded computational blocks, not 400 new theorems. The elementary inequalities are classical. No independent universal RH/GRH proof claimed.

## Reproduce
Run node verify.cjs and compare its JSON output to results.json. No dependencies. Executed in a JavaScript runtime before commit; no GitHub Actions or Lean replay. Fixed N=100000. Modular polynomial operations use safe integer products below 10^10; exact covariance products use BigInt. Three distinct coefficient algorithms: binary quadratic form enumeration, Euler pentagonal expansion of eta(z)eta(23z), and Euler recurrence from the degree of gcd(X^p-X,X^3-X-1) over F_p. This replaces the previous exhaustive root search. The first 20000 coefficient summary agrees with the earlier run.

## Blocks and recorded checks
101–140 theta/eta: 100000
141–180 Frobenius trace/determinant: 19184
181–220 Euler reconstruction: 100000
221–260 prime-power traces: 9700
261–300 signed weighted norm: 40
301–340 Abel summation: 40
341–380 zero-sum weights: 40
381–420 centered covariance: 40
421–460 formal prime-specific logarithmic derivative: 266400
461–500 discrepancy and sharpness witnesses: 120
Total 495564 recorded checks (some conjunctive). All passed. Earlier 182577 plus current 495564 = 678141 recorded checks, with overlapping ranges.

## Exact reductions
On the sum-zero subspace of the cyclic class-group representation, T_p=a(p)I and -1 <= a(p) <= 2. For any real weights w_p with sum w_p=0, subtract the midpoint 1/2:
|sum w_p a(p)| = |sum w_p(a(p)-1/2)| <= (3/2) sum |w_p|.
Sharp: assign opposite weights +1,-1 at a principal split prime (trace 2) and a nonprincipal split prime (trace -1). This improves the general normalized constant 2 only under the extra zero-sum hypothesis. It is not a bound of 3/2 for arbitrary weights.

For primes p_1,...,p_m and A_j=sum_{i<=j} a(p_i), summation by parts gives sum_i w_i a(p_i)=w_m A_m+sum_{i<m}(w_i-w_{i+1})A_i. For decreasing nonnegative weights the norm is at most w_1 max_j |A_j|. The forty separate 2500-integer blocks have local prefix envelope at most 32; this is not a universal or global prefix bound.

Centered covariance: (m sum w_i a_i - (sum w_i)(sum a_i))^2 <= (m sum w_i^2-(sum w_i)^2)(m sum a_i^2-(sum a_i)^2).
Prime-power trace b(p^k) equals sum of k-th powers of the two local roots, with the second root zero at the ramified prime. Formal Euler factor differentiation gives v_p(n)a(n)=sum_{j=1}^{v_p(n)} b(p^j)a(n/p^j). Verified for every prime divisor of every n<=100000; this does not establish analytic continuation or zero-freeness.

## Results
100000 coefficients, 9592 primes; 9872 positive, 10365 negative, 79763 zero; second moment 42081; max |a(n)|=4 in finite range. Prime traces: 1567 principal split, 3201 nonprincipal split, 4823 inert, 1 ramified. Trace sum = -66. Largest normalized norm across the 40 specified signed weight families = 459/2603. No claim that this is a bound over all weights.

## Open obligations
The authentic principal-level weighted matrix, its basis, norm and arithmetic weights have not been recovered. Default-branch code searches for the benchmark 1048.26974 and principal-level returned no hits, not proof of absence. The historical benchmark has not been reproduced, reduced or compared to the class-group normalized norm. No universal cancellation, arithmetic determinant theorem, certification, or main branch merge. Next step: recover exact operator specification and prove correspondence before transferring any bound.
