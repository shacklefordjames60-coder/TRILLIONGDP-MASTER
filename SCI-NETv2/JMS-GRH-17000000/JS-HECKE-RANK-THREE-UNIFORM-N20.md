# JShackleford CMIE: uniform large-P bound in the N=20 rank-three model

The [individual-margin argument](JS-HECKE-RANK-THREE-INDIVIDUAL-MARGIN-TRIANGLE.md) gives a normalized bound below 1.06 throughout P≥10^9 and P³≤n≤P⁵, at N=20 with cutoff h=486000 and the same rank-three residue model and weight compatibility. This is a parameter-uniform result for that model, not a bound for the full Hecke operator.

Use K,L as in the individual-margin argument, T=floor(n/P), and q=P^20. The degree guard follows from (1+P²)(P+1)n<q+1 for this entire range. The proof of the triangular constraint only uses this guard, the exact defect grading and the equivariant quotient identities. It does not use n=P⁵ or divisibility of n by P.

The finite geometric sums satisfy (S−w)/V<1/[P(P−1)], (S−w)/w<1/(P−1), and V/w<P. Therefore
```
K ≤ h+n/[P(P−1)] ≤ 1.001 n/P²,
L ≤ n/(P−1)+hP+(PK+n)/P² ≤ 1.001 n/P.
```
For the last comparisons use hP²/n≤486000/10^9 and P≥10^9.

The exact number H of pairs t,a≥0 with t+Pa≤L is bounded by the first term plus the integral of a decreasing linear function:
```
H ≤ (L+1)+(L+1)^2/(2P) ≤ 1.003 n²/(2P³).
```
Indeed, (L+1)/(n/P)≤1.001+P/n, so the ratio of the first upper bound to n²/(2P³) is at most (1.001+P/n)^2+2(P²/n)(1.001+P/n)<1.003. The quotient-dimension sum U obeys
```
U=(T+1)(PK+n+1−PT/2)
 ≤ (n/P+1)(n/2+PK+1+P/2)
 ≤ 1.001 n²/(2P).
```
The last ratio is bounded by (1+P/n)(1+2.002/P+2/n+P/n)<1.001. Thus HU≤1.005 n⁴/(4P⁴), and binomial(n+2,2)≥n²/2 gives
```
(q²+q+1)(HU)^10 / binomial(n+2,2)^20
 ≤ (1+q^−1+q^−2)(1.005)^10 < 1.06.
```

The exact integer formulas passed 24 boundary/interior comparisons with four large prime values. The inequalities above, rather than the samples, give uniformity. This closes the cutoff-2 test throughout this parameter family. It does not identify the residue model with the needed weighted Hecke lattices, cover all N or ranks, or reach the target 1+theta for arbitrary small theta.

**Next mode of attack:** audit the model-to-operator comparison at the pinned upstream theorem and isolate which other N, ranks and precision layers require new ingredients. No independent RH proof or Lean certification.
