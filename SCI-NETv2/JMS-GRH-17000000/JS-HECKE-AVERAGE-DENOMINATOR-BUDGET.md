# JShackleford CMIE: degree-sensitive denominator budget for invariant averaging

Dec 16 Eastern. A tighter exact arithmetic bound on the scalar clearing denominators in the published averaging construction. The matrix and its full Hecke application have not been independently rebuilt.

For m slots with nonnegative exponents α_i and d=Σα_i≤D, the exponent of p in the multinomial is
```
v_p(d! / ∏α_i!) = Σ_{j≥1} (floor(d/p^j) − Σ_i floor(α_i/p^j)).
```
Each summand is the floor of the sum of the remainders modulo p^j divided by p^j, hence is between 0 and m−1, and is also bounded by floor(D/p^j). Therefore
```
B(m,p,D) = Σ_{j≥1} min(m−1, floor(D/p^j))
```
suffices to clear every multinomial up to degree D. In particular if D<p^f, then B≤(m−1)(f−1), strictly better than mf for m,f≥1, and the actual D can save more. The finite sum stops as soon as p^j>D. Exact regression: 18,928 exponent vectors for p=2,3,5,7, m=1,…,4 and D=0,1,4,8,14 verified using the factorial valuation formula. The argument establishes the full range without enumeration.

## What can be substituted in the averaging construction

The [pinned invariant average](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/InvariantAverage.lean#L938-L973) uses η_α=p^(k² f)/multinomial(α) for m=k² entries. One can take η_α=p^B/multinomial(α) for degrees ≤D and zero in higher degrees. In a characteristic-zero valuation domain, denominators prime to p are units when the nonunit p is a prime integer, so these weights are integral. Adjointness on each degree d≤D follows after injecting to the fraction field: η_α=(p^B/d!)∏α_i!, a degree-wise scalar multiple of the factorial pairing. All linear substitutions preserve degree, including degrees >D where the chosen form is zero. The trace identity now uses multinomial(α)η_α=p^B, and the same degree cutoff and residue-field size conditions apply. This replaces the denominator-clearing input to the trace proof; it does not replace its Schur-algebra or conjugation argument.

Use the new scalar at the beginning of the congruence construction, not by dividing an already established modulo-w^c congruence. In [partial averaging](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/AveragingMap.lean#L572-L624), the N averaging factors would then contribute p^(NB), not p^(N k² f). The separate edge pairing factor is not reduced by this argument. If the same trace and pairing hypotheses are replayed with the smaller scalar, the central near-inverse scalar is p^(NB) times the unchanged pairing scalar; only then can the clipped colength budget use the smaller threshold. No assertion of a completed integration.

**Faster path:** compute B from digit-place counts and reuse the same invariant trace scaffold rather than expanding the averaging map just to estimate a denominator. Next verify the substitutions in the near-inverse step, and check separately whether restricting to the active Levi blocks lets m be reduced without losing the necessary trace identities. The uniform bound on the actual projection and independent RH remain open. No Lean run.
