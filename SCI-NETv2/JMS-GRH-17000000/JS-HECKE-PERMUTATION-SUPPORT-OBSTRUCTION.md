# JShackleford CMIE: even independent row permutations cannot replace Levi mixing

A strengthening of the [identity-only obstruction](JS-HECKE-IDENTITY-SUPPORT-OBSTRUCTION.md). The actual Levi acts simultaneously on the letters. Enlarge the test artificially: allow independent permutations of the rows within each of the two blocks at every letter, and require every such monomial translate to pass the boundary-defect cutoff. Even this enlarged collection of permutation tests leaves a normalized support count that diverges in every rank k≥3. Diagonal rescaling adds no support test.

## A family surviving every independent permutation

Let 1≤r<k, n≥8k and P≥2. At an even letter set the exponents on all k−r right-block rows in [0,floor(n/(8kP))]; at an odd letter do this for all r left-block rows instead. Call these the low rows. On all but one of the other rows choose any exponents in [ceil(n/(4k)),floor(n/(2k))]. Put the remaining degree on the last row. That remainder is at least n−n/2−n/(8P), hence at least n/(4k). Permutations within blocks preserve these bounds, regardless of how the permutations at different letters are chosen.

In the [pinned defect formula](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/TwistingData.lean#L157-L187), the selected root exponent y_s is on a low row and the opposite exponent z_s is on a high row. Consequently y_s−z_s≤−n/(8k) and the defect is at most n/(8kP)−n/(8k(P−1))<0. This holds for every letter and every permutation choice, so all these monomials survive a nonnegative cutoff.

## Normalized lower bound

If m is the number of low rows, there are at least (n/(8kP))^m (n/(8k))^(k−m−1) degree vectors in that letter. The total is binomial(n+k−1,k−1)≤(2n)^(k−1)/(k−1)!, giving a surviving fraction at least c_k P^(−m) with c_k=(k−1)!/(16k)^(k−1). For even N, the sum of m over all letters is Nk/2. The parahoric index is at least q^(r(k−r)), as witnessed by graphs of linear maps between complementary blocks. Thus the parahoric-normalized surviving support is at least

    [c_k P^(r(k−r) − k/2)]^N.

The exponent is positive since r(k−r)≥k−1>k/2 for all k≥3. Already at k=3,r=1 this lower bound is (sqrt(P)/1152)^N, exceeding 1+theta in the P=2^61−1, N=20, n=P^5 example of the previous checkpoint.

An exact check took the worst boundary exponent in each low/high block at once; 6,048 evaluations across 126 parameter sets stayed strictly negative. The algebra above, not the finite samples, establishes the obstruction.

**Research decision:** skip further permutation-only pivots or relabellings as a path to the uniform estimate. The genuine gain must come from a coefficient-mixing operation, such as unipotent shears in rank three, or a method that exploits the full Levi action. The actual subspace may be small; this does not bound it below and is not an independent RH proof.
