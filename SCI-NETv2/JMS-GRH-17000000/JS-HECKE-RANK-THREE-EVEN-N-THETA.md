# JShackleford CMIE: even-length rank-three bound with target 1+theta

Extend the [individual-margin argument](JS-HECKE-RANK-THREE-INDIVIDUAL-MARGIN-TRIANGLE.md) beyond 20 letters. In the same rank-three residue model, let N≥12 be even, q=P^N, P³≤n with n⁴≤q, h≥1 and 0<theta≤1. If P≥100N(h+4)/theta, the normalized compatible dimension is strictly below 1+theta. The claim is for this model only, not for the full arithmetic operator.

There are m=N/2 odd slots. The two edge weights at the even target are P^(N−3), P^(N−1), so division by the Frobenius graph relation still shifts that defect numerator by −w with w=P^(N−1). The degree guard holds: (1+P²)(P+1)n≤4P^(3+N/4)<P^N. The forced first contraction, zero-defect grading and distinct edge factors therefore give the same triangular inequality t_k+P a_{k+1}≤L as before. Summing over sectors and depths gives the upper bound (HU)^m with the same K,L,H,U formulas, now at general even N.

Put δ=(h+4)/P≤theta/(100N). The geometric estimates give K≤(1+δ)n/P² and L≤(1+δ)n/P: for the L bound, the corrections to 1 are at most h/P+2/P+1/P+2/P²≤δ. In the H estimate, (L+1)/(n/P)≤1+5δ/4 since P/n≤1/P²≤δ/4; the first-term contribution relative to n²/(2P³) is at most (δ/2)(1+5δ/4). Thus H≤(1+4δ)n²/(2P³). The bound U≤(n/P+1)(n/2+PK+1+P/2) gives U≤(1+4δ)n²/(2P), using P≥5, n≥P³ and δ≤1/100. Their product is at most (1+9δ)n⁴/(4P⁴). Normalizing by (q²+q+1)/binomial(n+2,2)^N cancels P^(4m)=P^(2N), leaving at most
```
(1+q^−1+q^−2)(1+9δ)^m
 ≤ (1+9δ)^(m+1)
 ≤ 1/(1−9Nδ)
 < 1+theta.
```
The penultimate step bounds binomial coefficients by the corresponding powers of m+1. The exact formula was cross-checked at 55 parameter choices; uniformity follows from the displayed inequalities.

## Upstream source-level audit
At the pinned [TwistingData.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/TwistingData.lean#L123-L187), the alternating ordinary and inverse-transpose action, strict defect threshold, and all-Levi-translates condition are the hooks used by this calculation. At [exists_isEdgeCondition](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean#L688-L726), the actual proof uses the residue defect module as S. In rank three the prescribed cutoff is 3 times defectThreshold, i.e. h=1215·frobExp·N² from congruencePrecision=5N·multinomialExponent and defectThreshold=3k·congruencePrecision. This identifies the numerical place where a compatible-space bound would be used; it does not replace or reproduce the averaging map, mixed-characteristic congruences, or the colength argument. No Lean replay was performed.

**Next mode of attack:** prove the explicit residue-module identification in the rank-three lane and then handle the large-P restriction or the remaining ranks. No independent RH proof.
