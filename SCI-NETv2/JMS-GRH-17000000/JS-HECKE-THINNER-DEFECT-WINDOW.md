# JShackleford CMIE: reduce the averaging defect window to 7c

Dec 16 Eastern. A sharper coefficient-window implication using the published weighted Frobenius filtration. It preserves the required pairing precision and does not supply an independent proof of the filtration or RH.

Let c≥1, Δ be the output defect, E=(1−1/q)Δ, and D the copy weight of a monomial. The pinned [two signed Gauss-level estimates](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/FrobeniusFactors.lean#L660-L707) give divisibility at each sign by w to the power max(0,ceil(±(E−D)/2−L)), where L=Nnk(ℓ+2)/(2P^ℓ)≤1/2. If the coefficient is not divisible by w^c, each of those nonnegative integer exponents is at most c−1. Hence |E−D|≤2(c−1+L)≤2c−1. The [defect rescaling loss](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/FrobeniusFactors.lean#L707-L730) is |Δ−E|≤1 under the same size hypotheses. Therefore
```
|Δ−D| ≤ 2c.
```
This improves the broad working allowance 3kc without expanding any entries. For a surviving coefficient in the one-copy contraction, its source monomial has all other copy weights zero by Levi-conjugation invariance; the [same source argument](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/AveragingMap.lean#L366-L416) now gives this bound for the surviving normalized row weight D.

## Threshold substitution

Use bad row weight D>5c (integer row weight >5c·P^ℓ). Then:
- Δ>7c forces D>5c, so the invariant average kills the large-defect coefficient modulo w^c.
- D>5c forces Δ>3c. The underlying halfway lattice divisibility already applies at Δ≥3c with j=c in [Edges.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/Edges.lean#L738-L768). Adjointness brings this divisibility to the pairing by the same transposition argument, so the replacement of one average by a scaled identity evaluation still preserves the pairing modulo w^c.
- Halfway lattice forms themselves satisfy the new common condition Δ>7c because it is weaker than the Δ≥3c support restriction available on those forms.

Thus the scalar-parametric insertion/telescoping argument can use C with defect threshold 7c instead of 3(3kc), retaining the original ring precision and all other hypotheses. The corresponding residue space is no larger. To use the existing volume wrapper requiring integer t and threshold 3t, one valid choice is t'=max(2(k+1),ceil(7c/3)). With c≥1 and k≥2, t'≤3kc, so replacing the old t cannot strengthen the required degree hypothesis. This yields a smaller slab input whenever t'<3kc. No specific improvement in the actual Hecke rank is asserted without replaying the remaining dimension comparison.

**Faster path:** spend smaller-window slack on the exceptional-direction estimate, not full expansion. This checkpoint still depends on the pinned generic-matrix Gauss-level estimate and the orbit dimension comparison; no Lean execution or independent RH proof.
