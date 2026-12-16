# JShackleford CMIE checkpoint: Pieri cycle-sum recurrence

2026-12-15 Eastern. Independent derivation of an already published geometric factor, conditional on the upstream signed-volume identity; not a new result about RH.

## Exact evaluation without enumerating permutations

Put x=1/q, 0<x<1. For a permutation matrix T of k letters, decomposition into cycles gives det(I−xT)=product over cycles of (1−x^length), which is positive. A cycle of length l contributes sign (−1)^(l−1). Set a_0=1 and a_k=(1/k!) times the sum over permutations T of sign(T)/det(I−xT).

Count permutations by the cycle containing letter k. Choosing and arranging its other l−1 labels gives (k−1)!/(k−l)!. Thus k*a_k=sum over 1≤l≤k of a_(k−l)*(−1)^(l−1)/(1−x^l). Equivalently, the generating function A(z)=sum a_k*z^k satisfies
```
log A(z) = sum_{l>=1} (-1)^(l-1) z^l / [l(1-x^l)].
```
For |z|<1 the series is absolutely convergent. Subtract the same identity at x*z to obtain log A(z)−log A(x*z)=log(1+z). Therefore A(z)=(1+z)A(x*z) and
```
(1−x^k) a_k = x^(k−1) a_(k−1).
```
Multiplying by (1−x)^k gives the normalized signed slab fraction R_k:
```
R_0=1;     R_k=R_(k−1) * (q−1)/(q^k−1).
```
There are k recurrence steps (not a claim of linear bit complexity). For k=2 this gives 1/(q+1), agreeing with the preceding direct rank-two calculation. As an exact regression, for q in {2,3,4,5,11} and k=1,...,7 I compared the recurrence with 29,565 individual permutation terms, reduced as rational numbers: 35/35 comparisons agreed. The denominator in this explicit sum was product over cycles of (q^length−1); its sum must equal k! / product_{i=1}^k(q^i−1) before multiplying by (q−1)^k/k!.

## Faster path and proof boundary

Do not enumerate permutations or rederive this scalar at each prime. Its reciprocal is the complete flag count: choose the first line in (q^k−1)/(q−1) ways and recurse on the quotient. For a two-block split r | k−r, choosing the r-plane and refining flags on that plane and its quotient yields exactly the complete flag count over the residue field. This explains the arithmetic cancellation of the factor once the local subgroup and dimension comparisons are in place. It does not establish those comparisons.

Next proof target: isolate the coefficient-detection premise in the actual Levi action. The published packing argument injects m^(kN) copies of the defect subspace into a flag-by-lattice-point array by finding a nonzero translated coefficient in the prescribed cone. The recurrence here replaces only scalar evaluation; a shorter independent proof must still justify that injectivity (or find a different upper bound on the defect dimension) in the genuine Hecke construction. No new actual Hecke witness or global RH bound.

Sources: upstream [signed-volume identity](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/PieriCone.lean#L362-L414); [packing injection](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/DefectCount.lean#L674-L732); [flags/volume comparison](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/DefectCount.lean#L915-L983).
