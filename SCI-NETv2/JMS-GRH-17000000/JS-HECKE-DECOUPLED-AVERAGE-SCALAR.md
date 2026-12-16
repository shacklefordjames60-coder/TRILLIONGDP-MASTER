# JShackleford CMIE: decouple the two scalar losses in Hecke pairing

Dec 16 Eastern. This is a source-traced, symbolic integration of the smaller averaging scalar into the paired near-inverse, with the published contraction and edge hypotheses retained. No Lean replay or independent RH proof.

## Parameters

Let c₀ be the original edge-pairing exponent per letter, and B the proved [degree-sensitive averaging exponent](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/cf16f638298ef277d84aed9635d197980aacd700/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-AVERAGE-DENOMINATOR-BUDGET.md), using the same degree D and k² slots. Set b₀=p^(Nc₀), a=p^B, A=a^N. Do not normalize the two scalar contributions to the same exponent; the pointwise b·b′=b₀ stays unchanged.

## 1. All-letter averaging with a free scalar

In the pinned [partial-average definition and proof](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/AveragingMap.lean#L448-L567), replace the evaluation functional for an unaveraged letter with a·ev₁ and choose each I_j with that same comparison scalar. At J=∅ multilinearity yields A·I. At J=all this choice affects neither the bad-coefficient criterion nor change of frame: only conjugation invariance of I_j and vanishing on bad monomials are used. For one insertion J→J∪{j}, the contracted polynomial ψ is built with the fixed edge pairing b. Every unaveraged functional is conjugation invariant because evaluation at the identity is, regardless of a. The proof that the bad coefficients of ψ are in (w^c) uses the contraction-weight and halfway-pairing estimates, not an equality between a and b₀. Applying I_j−a·ev₁ gives the insertion congruence at the **same** precision w^c. Summing the insertions gives ⟨Av h,h′⟩_b ≡ A⟨h,h′⟩_b (mod w^c). This argument does not divide a congruence by a power of p and therefore does not lose precision.

## 2. Paired near-inverse

Write Add for the pairing map and Z(Av) for the near-inverse with Av on each edge. The pinned [pairing identities](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean#L920-L984) give Add Z(I)=b₀ I by the left inverse of Q′ and the cancellation b·b′=b₀, independently of the average. Entry by entry Add[Z(Av)−A Z(I)] is a sum of the edgewise congruences just proved; it lies in (w^c). Therefore the new scalar is
```
Add Z(Av) ≡ A b₀ I = p^[N(B+c₀)] I   (mod w^c).
```
The original precision inequality p^(2Nc₀)·w | w^(c−1) remains sufficient because B≤c₀. The defect and dimension cutoffs can remain unchanged. For the [minimum-precision lift](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/5b9c59dde99a42f9636ca03fc6267ac95c893174/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-NEAR-INVERSE-MINIMUM-PRECISION.md), the new sufficient cutoff is p^[N(B+c₀)]·w; for a discrete uniformizer use one step beyond the new scalar order. This is not the incorrect exponent 2NB: the b₀ term is still paid in full. The conditional saving in p-units is N(c₀−B).

**Faster path:** preserve the existing modulus and reuse the published defect-space comparison while testing the smaller scalar. Next replace an actual arithmetic dependency, e.g. prove the necessary weighted coefficient bound for generic Frobenius contractions or construct their residual image directly. A smaller certified denominator is useful, but it does not independently establish either of those inputs or provide an RH proof.
