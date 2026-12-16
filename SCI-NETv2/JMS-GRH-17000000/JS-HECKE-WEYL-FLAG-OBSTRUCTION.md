# JShackleford CMIE: why Weyl flags alone do not detect defect coefficients

2026-12-15 Eastern. A structural obstruction for the finite-residue two-letter polynomial action; not a full exceptional-prime instance satisfying the ambient size constraints, and not an RH proof.

## Exact witness in a non-diagonal Levi block

Use an alternating cycle of two letters, q=P², over the residue field F_q with the second embedding a P-Frobenius twist. Use three rows split into a block of size two and a block of size one. Only rows 0 and 1 are used. Write x for the even variables and y for the odd variables. The action uses the usual substitution at the even letter and the inverse-transpose substitution at the odd letter. The only within-block simple root is (0,1).

Take f=x_0 x_1 y_0 y_1, degree 2 per letter. Both Weyl representatives of the size-two block (identity and the row transposition) preserve f up to a unit. Its unique monomial has defect 1 at both letters for root (0,1): the coordinate differences vanish, leaving the root coordinate equal to 1. Even multiplying these representatives on the right by a diagonal matrix does not help. Thus extracting all within-block nonpositive-defect coefficients after these Weyl substitutions misses f entirely.

In contrast the upper unipotent in the same block with upper entry 1 sends x_1 to x_1+x_0, and y_0 to y_0−y_1 (the second embedding fixes 1). The coefficient of x_0²y_1² is −1, nonzero in any characteristic. Its root coordinate is zero at both letters; each signed difference is −2. Therefore its defect at either letter is −2(1+P)/(q−1)=−2/(P−1). This is a detected coefficient. The across-block root (1,2) has defects 2P/(q−1) at the even letter and 2−2/(q−1) at the odd letter for this monomial. More generally, every Levi translate of f has at most 2 at the root coordinate, and each signed difference is at most 2 in absolute value; hence defects across the blocks are bounded above by 2+2/(P−1)≤4 for every such translate. In particular f belongs to the across-block threshold subspace whenever h≥4, including a threshold of 3t under the source hypotheses on t. The failure is inside the coefficient-extraction step, not merely outside the tested subspace.

The formulas cleared by q−1 were checked at P=2,3,5,7,11,13,17. That check is not needed for the proof.

## Narrower obstruction for testing one coefficient in an affine chart

For one even letter write f_e=∏_{a∈F_q, a≠t₀}(x_1−a*x_0), homogeneous of degree q−1. Under x_1↦x_1+t*x_0, the coefficient of x_0^(q−1) is ∏_{a≠t₀}(t−a). It is zero on all chart parameters except t₀. Exact finite-field regression on 208 choices of (t₀,t) over prime fields of size 2,3,5,7,11 gave precisely that support. This only rules out using a fixed proper subset to guarantee detection **of this chosen coefficient** in the worst case; it does not rule out finding a different coefficient, symbolic reductions, or estimating dimension without evaluating flag-by-flag.

**Faster-path decision:** no generalization of the previous rank-two direct count by reducing flags to Weyl permutations. Avoid explicit flag enumeration by treating coefficient sampling as a linear evaluation map; a meaningful next question is whether its required rank admits a symbolic bound in terms of the within-block root actions. Using the upstream all-flag detection lemma for that step remains a dependency, not an independent substitute.

Sources: upstream [least-height coefficient detection](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/DefectCount.lean#L442-L487); [CMIE rank-two bound](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/e6b31f180dba71cbf13d4ad88b6da600e1328d93/SCI-NETv2/JMS-GRH-17000000/JS-RANK-TWO-DEFECT-DIRECT-COUNT.md).
