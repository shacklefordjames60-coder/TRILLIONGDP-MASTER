# JS — disjoint oppositely oriented interpolation charts

Dec 28 08:30 ET. Extends 9255a14673b1ca1ab51ff2e89b960927f5595f1a (homogeneous-order obstruction) and 6e1169e0f7832c7a3c51070d8828587d5b622ff1 (exact parity mean). New source-dependent constructive mathematical improvement, not a real Hecke pairing, a fresh Lean compile, or independent RH proof. Separate reconstructed benchmark remains 1048.26974 vs 2.

Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207, Depth.lean: entryCoeff, lowPowerForms, entryFormValue_pow, exists_specializeShallow_polyAction_X_eq_sub, exists_eval_eq_dotProduct_of_mem_span, entryFormValue_injective, specializeShallow_polyOfCoeffs_mem_vanishingIdeal_pow, exists_le_weight_of_mem_deepForms. Use the same Frobenius cycle, P, N, fixed first/second global blocks sizes r and b=k-r>=r. All source global degree/pairing hypotheses remain unchanged.

## 1. Chart building block on arbitrarily sized disjoint subblocks

For a component consisting of a first-block rows and d second-block columns, let h=min(a,d). Match h row/column pairs. When a<=d, add all edges from the a rows to the d-a unmatched columns. Give deep variables on the matched coordinates exponent 1 (order P), and on the unmatched columns exponent 2a (order P^(2a)). When a>d, interchange rows and columns: every unmatched row connects to the d columns, and gets exponent 2d. The low-power interpolation proof is the source proof on each component. In the row-heavy case transpose the chart incidence and swap even/odd roles (the sign in the coefficient is a unit); the same determinant of distinct power monomials applies.

Explicitly, on the partial dense side, at each target letter there are exactly h offsets with the needed source parity among j=0..2h-1. The h×h coefficient matrix of the corresponding generic shallow variables raised to distinct P-powers has nonzero determinant by the source determinant lemma; it isolates all coordinates belonging to a dense row/column. The remaining matched coordinate at each index is obtained from its j=0 star after eliminating these dense positions. This yields every coordinate of the component for BOTH target parities. The chart has e=h(1+|a-d|) independent residue parameters and the sum of the per-row deep exponents is exactly 2h+2h|a-d|=2e.

## 2. Disjoint union preserves the actual interpolation interface

Partition the r rows and b columns into disjoint paired components, each with positive numbers on both sides; use the union of these edge charts. All chart entries still lie in the original global crossblock (first-block rows, second-block columns). Therefore A²=0, g=1+A is invertible with inverse 1-A, and the source specialization-to-translation proof holds with precisely the same per-edge coefficients. The shallow variables used in each component are disjoint from all others. The low-power families span each component, so their direct sum spans all e chart coordinates at every target letter. This is the exact spanning property used by the source to express every entry and every order-power value by polynomials of cost <1; it supplies injectivity of the points too. Because N is even and each row is deep in exactly half the letters, the product of the chosen orders is q^(sum_row_exponents/2)=q^e, the point-count bound with equality. These are the concrete premises of exists_le_weight_of_mem_vanishingIdeal_pow in the pinned source argument. A form deep under all GL translates is deep under all g in this union chart, so retains the required vanishing multiplicity. Hence the same dimension-count proof bounds the summed depth-space ranks by W times the mean:
 D_partition = N n/(2k) * sum_components [2h/P + |a-d|/P^(2h)].
Here W=binom(n+k-1,k-1)^N. This is a constructive mathematical extension of the source proof, not a checked Lean theorem.

## 3. Two oppositely oriented components improve the endpoint cost

For r>=3 choose integers s,t>=1 with s+t<r, and split into components (r-s,t) and (s,b-t). The first is row-heavy, the second column-heavy. Their exact sum of row costs is
 C_(s,t)=2(s+t)/P + (r-s-t)/P^(2t) + (b-s-t)/P^(2s).
For comparison the source single-component exact sum is C0=2r/P+(b-r)/P^(2r).
Take min(C0, min_(s,t) C_(s,t)). This never worsens the preceding D_star. Only (r-1)(r-2)/2 pairs to compare, 136 for r=18; no enormous weight enumeration. Multiplication by P^(2r) makes all comparisons integers. For r=b=18, P=535919 and s=t=1, the chart has 17 edges per component (34 total), with 4 matched coordinates at order P and 32 high-order coordinates at P². Hence C_(1,1)=4/P+32/P²; C0=36/P, a factor 9/(1+8/P)=8.999865653... improvement over the already sharpened parity mean. This is roughly a 162-fold reduction of the original loose D for that balanced slice, not a universal factor. In the candidate P=535919,r=18, illustrative b=100 gives factor 8.99952, b=10^6 gives 6.13708, b=10^12 gives 5.99997 selecting s=2,t=1, b=10^30 gives 3.59999 selecting s=4,t=1; for enormous b the original chart may be best. These are symbolic parameter examples, not source ranks.

By reusing the prior exact endpoint factorization, the new analytic bound is l <= (D_partition_best+c2+delta m)M0 with the same source hypotheses, c2=2N c0 and M0=|V|W. Any global application must use the actual relevant r,k values, not the balanced example or an assumed improved reconstructed-grid benchmark.

## 4. Validation

81 component sizes 1..9 on each side: exact order-product budgets; 162 full-rank finite-field component matrix fixtures across the two target parities, using nonzero Vandermonde coefficients (P=101 characteristic for the fixture; independently assigned shallow coordinates on relevant distinct letters). 25,908 exact combined-chart budgets for r=3..18 and r<=b<=45. All pass. General determinant and product-of-charts proofs above establish the conditional construction; fixtures are not actual principal-level operators or physical measurements.

Next: derive an optimized multi-component partition bound and prove whether two components suffice among this chart family, and trace actual r,k dependence into the global inequality. Reusable method: combine independent sparse interpolation certificates with opposite orientation, exploiting the alternating coordinate parity rather than trying to increase uniform orders.
