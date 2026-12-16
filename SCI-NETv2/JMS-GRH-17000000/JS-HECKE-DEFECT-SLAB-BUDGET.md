# JShackleford CMIE — exact slab budget for the Hecke defect count

**Proved here:** a sharper elementary end of the defect-count argument. **Still upstream:** the defect-space comparison with the cone and the precise flag-volume relation. This is not an independent RH proof.

The [pinned comparison](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/DefectCount.lean#L752-L779) bounds the defect space through a translated degree slab with 1≤D_i≤n+E, E=4tP^(2r); the [flag normalization and final estimate](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/DefectCount.lean#L915-L983) leave the ordinary volume of that slab. There are N letters, k≥2 coordinates per letter, and degree n per letter. This checkpoint starts **after** those two arithmetic/combinatorial inputs.

1. For a single letter the simplex of nonnegative real coordinates with total degree ≤D has volume D^k/k!. Subtract the simplex ≤D−1 and multiply independently over the N letters. Since the difference D^k−(D−1)^k is increasing for D≥1, the exact worst-case slab volume for these intervals is [(U^k−(U−1)^k)/k!]^N with U=n+E.
2. Dividing by the number M=binom(n+k−1,k−1)^N of degree-n monomial tuples gives an exact rational sufficient test for the post-normalization comparison: [(U^k−(U−1)^k)/(k!·binom(n+k−1,k−1))]^N ≤ 1+θ. This test needs no enumeration of edge classes or monomials. It is a worst-case sufficient check, not a necessary condition for the actual defect.
3. For huge symbolic N, avoid expanding the exact powers. Integrating k·x^(k−1) over [U−1,U] and using binom(n+k−1,k−1)≥n^(k−1)/(k−1)! gives ratio ≤(1+E/n)^(N(k−1)). For rational θ>0, the cheap sufficient condition

       (2+θ) N (k−1) E ≤ 2 θ n

   then works: log(1+x)≤x for x≥0 and log(1+θ)≥2θ/(2+θ). The latter follows by differentiating the difference, whose derivative is θ²/[(1+θ)(2+θ)²]≥0 and whose value at 0 is zero. This relaxes the pinned elementary sufficient condition 2NkE≤θn when 0<θ≤1, without changing the prior comparison hypotheses.

**Faster-path decision.** Use the cheap rational condition for budget screening and the exact difference for small-scope verification; do not build a giant edge matrix to check this last step. The next independent target is the comparison leading to the slab (or a genuinely different upper bound on the normalized defect dimension); better constants after that comparison do not discharge it. The averaging congruence is also a separate obligation for a full independent Hecke argument.
