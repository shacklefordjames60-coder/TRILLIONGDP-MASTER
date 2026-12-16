# JShackleford CMIE: arithmetic dimension to Pieri volume without polynomial packing

Dec 16 Eastern. A direct arbitrary-rank comparison with a larger degree allowance. It replaces the power-packing step, not the upstream signed geometric volume identity for arbitrary rank, and is not an independent RH proof.

Fix an even length N, q=P^N, two blocks r | k−r, and the cross-block root a=r−1. Let S_h be the subspace of forms of degree n in each letter for which every Levi translate has zero coefficient at exponents of cross-block defect >h anywhere. Work over the residue field (or an extension with the same Frobenius action). Let L be the Levi and B its subgroup lower triangular on each block over the residue field.

## 1. Direct injection without packing

For nonzero f∈S_h, choose a coefficient of globally least height among Levi translates, using variable heights row index at even letters and negative row index at odd letters. The minimum exists because the monomial degree set is finite. For each adjacent within-block root, the complete root orbit of the chosen translate stays in the Levi orbit. The [direct residue-field root inequality](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/d5160cab9cf97a1f559d9722dde18e0b1ffb087d/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-WEIGHTED-PROJECTIVE-ROOT.md) therefore gives nonpositive defect at every letter for that root. The cross-block defect is ≤h by S_h. The same exponent occurs after some representative of B\L: write the chosen translate as b times a representative. The triangular b action sends each variable to a nonzero diagonal multiple of itself plus terms of larger height, including at odd letters by inverse transpose. Thus the lowest-height coefficient in question can only be multiplied by a unit, not supplied by another monomial. Recording the eligible coefficients at all representatives is an injective linear map. Consequently dim S_h≤[L:B] times the number of eligible integer exponent arrays E. This uses no Frobenius exponent packing.

## 2. Transfer exponent arrays using disjoint unit cells

For each eligible α and each letter, use perturbation coordinates u_0,…,u_(k−2),v∈[0,1), put δ_b=u_b for b<k−1 and δ_(k−1)=k−1+v−Σu_b. These cells are nonnegative, each has Euclidean volume 1 by its triangular Jacobian, and total degree rises by [k−1,k). Cells based on distinct α are disjoint up to boundaries: in each letter the first k−1 integer entries determine α since it has degree n, and the first k−1 intervals have unit width. A perturbation raises any defect by at most k+k/(P−1)≤2k, using the geometric sum of the cyclic defect weights and 0≤δ_b<k.

For root b, define μ_l=P^(2(b−l)) for l≤b and zero otherwise. Let σ_b be (P²−1)μ in even letters and zero in odd letters. Its defect at root l is P²μ_(l+1)−μ_l at even letters, or P(μ_(l+1)−μ_l) at odd letters (sum the geometric series). Both are ≤0 at all roots, and ≤−1 at its own root. Its degree per even letter is P^(2(b+1))−1. The signs and sums were cross-checked in 2,024 exact root comparisons; the geometric series proves all parameters.

Translate all the cells by σ=hσ_a+2kΣ_{b=0}^{k−2}σ_b. Then all defects of the shifted cells are ≤0. Thus #E is bounded by the volume of the zero-defect cone in the product slab whose upper degree endpoints are n+E_s, with
```
E_even=k+h(P^(2r)−1)+2k Σ_{j=1}^{k−1}(P^(2j)−1),
E_odd=k.
```
This gives a direct flag-times-cone inequality in every rank. It is weaker in constants: charging all roots for the cells can cost on the order of P^(2(k−1)) rather than P^(2r) in the published packing route.

## 3. Sufficient range for the normalized dimension

Using the [published cone volume fraction](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/DefectCount.lean#L912-L983), the total flag count cancels that fraction. The two-block parahoric index times [L:B] equals the total flag count, by first choosing the r-plane and then refining flags in it and its quotient. For n>0, each degree-slab factor is at most (n+E_s)^(k−1)/(k−1)!, while binomial(n+k−1,k−1)≥n^(k−1)/(k−1)!. Therefore a sufficient criterion for the normalized upper bound 1+θ (θ>0) is
```
(k−1) Σ_s E_s / n ≤ θ/(1+θ),
```
since log(1+x)≤x and log(1+θ)≥θ/(1+θ). One can also compare the exact slab product against the monomial count without this exponential relaxation.

**Faster-path decision:** when the displayed budget fits, use coefficient injection and unit cells rather than the full polynomial-packing argument. Where it does not fit, the next concrete task is a narrower cell shift that charges only the cross-block root, or a separate comparison for those parameters. No claim that the stronger size requirement holds for the entire published Hecke regime. No Lean run, global arithmetic inequality, or independent RH proof.

Comparison: [pinned power-packing injection](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/DefectCount.lean#L665-L760).
