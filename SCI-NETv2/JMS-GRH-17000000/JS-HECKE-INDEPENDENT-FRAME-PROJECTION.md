# JShackleford CMIE: multi-letter removal by independent frames

This gives a joint test beyond the [one-predecessor obstruction](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/232a96cd5ff68196c7c33020817c20240c52742a/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-INCIDENCE-BUDGET-OBSTRUCTION.md). The cost to add selected same-parity letters is a rank and degree condition, not another incidence factor.

Keep the notation of the [incidence power budget](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/e1c04c9f0b788af2cbd456ac7af2a9799981b211/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-INCIDENCE-POWER-BUDGET.md). Fix a letter i, j=i−1 cyclically, and let C be the Levi block opposite the distinguished block at i, of rank d_C. Choose a set T of letters of the same parity as i, with t=|T|≤d_C−1. The block C at each s in T has degree D_s. Suppose sum_(s in T) D_s≤q−2. For a positive integer h, assume
```
q M_i − sum_{s notin {j} union T} w_{is} D_s − w_{ij}(h−1) > (q−1)H.
```
Under the same rank and interpolation assumptions as the adjacent-letter test on the distinguished block, the same incidence polynomial F is then forced to the power ceil(h/P).

## Removing the added projections

In the opposite block C at each s in T project the entire degree onto a coordinate row. Use distinct rows and avoid the cross boundary row. Coupled with the previous extraction of full distinguished degree at i, these projections make the negative cross contributions at all selected s zero, giving exactly the stated lower bound for the defect numerator whenever the j boundary exponent is less than h. Therefore all such extractions vanish.

The C block acts, on these selected coordinate lines, with the same transpose or inverse-transpose parity and letter-dependent Frobenius changes. Transporting the selected evaluation vectors by the inverse of their respective field automorphisms gives every ordered independent t-frame in F_q^{d_C}: the coordinate vectors were distinct, and the general linear group is transitive on independent frames. Remove all its other substitutions as invertible substitutions on coefficient variables. This reasoning is compatible with fixing the separate block's group element for the distinguished and predecessor projections. Even if i is in T, the two projections use different blocks.

For each coefficient whose j boundary exponent is below h, after the distinguished-block specialization at i, the polynomial in the T vectors has total degree at most sum D_s. It vanishes on all raw tuples whose inverse-Frobenius-normalized tuple is independent. The coordinatewise field automorphisms are bijections, so this set has density
```
product_(a=0 to t−1) (1−q^(a−d_C)) > 1−1/(q−1).
```
The strict inequality follows by bounding the product below by 1 minus the sum of its omitted fractions and bounding that finite sum by the full geometric series. More than (q−2)/q of the grid is therefore covered (also when q=2). A nonzero polynomial of total degree at most q−2 can vanish on at most (q−2)/q of the grid, by induction on the number of variables using the univariate root bound. Apply this coefficientwise with the remaining polynomial variables. Importantly, the degree bound is on the raw evaluation variables, not on polynomials after raising their inputs to Frobenius powers. The coefficients vanish identically without the T projections. The previous Hasse derivative argument now applies and yields F^ceil(h/P).

For T={i−2} and N≥4, this removes the second-largest weight in addition to the largest at j, so the first unavoidable residual weight is q/P³ rather than q/P². The test does not remove all large weights; opposite-parity earlier letters in the distinguished block may impose extra incidence constraints. The density inequality was checked for 216 finite-field-size, rank and frame-size combinations. No uniform Hecke estimate or independent RH proof follows.
