# JS-POSITIVE-FACTOR-SOURCE-SCALE-OBSTRUCTION

2026-12-28 22:30 ET. Continues JS-NEGATIVE-FRAME-SOURCE-SCALE-OBSTRUCTION at 5a3e047e615d0655c9392776ee672e054030c898. Source-derived scalar-credit ceiling, not a fresh Lean replay or an independent RH result.

Pinned source 7debf309b516d638efd26ab3da8f8975bae00ac5:
- src/New/OneLift/ComparisonOperator/LineCoordinates.lean, exists_isHomogeneousOverEntries_smul_stackedDetProdCoords: degree n <= (10m+1)q and positive integral clearing H <= n^(3n). Here H is the *positive coordinate clearing integer*, not the halfGap r^8.
- src/New/OneLift/ComparisonOperator/FirstFactors.lean, firstFactorSize_sq_le_exp and exists_isIntegralAndSmall_leftSideSeries: q=f(b+offWeight+(m+1)gap), n<=M; first-factor scale is chosenGroupOrder^2*c2*H*c0*conj(c1)*c. The class-sum norm bound contains H^2 M^(9(12m+1)q); all three kernel scales can be held fixed if the alternative C is a positive integral clearing at the same degree. The proof of class-sum integrality needs the cleared polynomial to be integral in the relevant coefficient rings, not merely small at a single prime. 
- src/New/OneLift/ComparisonOperator/GluingMaps.lean, firstFactorScale, firstFactor, glue: first-factor scalar is independent of twist/choice and glue is linear in it.
- src/New/OneLift/LiftVolumeHeight.lean, comparisonOp, normSqAt_comparisonOp_le, heightLe_det_liftCompression_ratio: the determinant's archimedean allowance per dimension d is 3A, A=f*m*b*(log b)^2.

## Bound
If C divides H and provides the same integral clearing, replacing H by C in the construction multiplies glue by C/H and U by (C/H)^2. A d-dimensional determinant multiplies by (C/H)^(2d), so the absolute archimedean log-credit is 2d log(H/C). The twist/trivial determinant ratio is invariant; this is a ceiling on saving in the numerator-side arch allowance, not a claimed improvement to the actual height estimate with unchanged p-adic budgets.

Source Magnitudes.lean: M_mem_Icc gives log M <= 22 log b. m<=2 sqrt(x), gap<=exp(27)*x^40, offWeight/b=x/x1. AdmissibleData.lean defines f as number of infinite places (card Phi). scale_inequalities_small implies log b>=exp(6400), x>=exp(640000), x1>=x^1000 and b>=x^100000. Therefore offWeight/b<=x^(-999)<1/2, and (m+1)gap/b<=3 exp(27)*x^(-99959.5)<1/2, so q<=2 f b. Since m>=1, n <=22 f m b. Hence
  2 log(H/C) <= 6 n log M <= 2904 f m b log b.
  [2 log(H/C)]/(3A) <= 968/log b <= 968 exp(-6400) < 2^(-6390).
This bound is uniform in the lift and dimension, so it persists for a dimension-weighted sum over lifts. Even removing the whole positive clearing H cannot materially shrink the source's coarse dominant arch allowance. This does not bound the separate p-adic benefit of a new, simultaneously integral normalization.

Local polynomial estimate: even at the maximum H bound, its 6n log M contribution is at most 2/5 of 6(10m+1)q log M+9(12m+1)q log M for m>=1 (assuming q log M>0). The coordinate size term and class/kernels remain. These are bounds on source estimate terms, not a lower bound on the actual norm or actual dimension.

## Validation and next direction
Checked 448 exact integer endpoint coefficient combinations for the degree/credit/ratio inequalities; 1,000 exact m-values for the polynomial coefficient fraction; no discrepancies. Symbolic inequalities above cover all admissible parameters regardless of tests. The exact symbolic triage avoids materializing any enormous hook integer, matrix or full set of places. No fresh source build, actual Hecke pairing or determinant was computed. Prior reconstructed benchmark 1048.26974 vs target 2 is unchanged; not a proof.

Rule out positive and negative scalar clearing *alone* as a dominant arch-height reduction. Next examine source determinant ratio p-adic bound / projection clearing in LiftVolumeHeight.lean and UpperBound/Divisibility/JetExponent.lean for cancellation of shared normalization, or return to genuine local exceptional-prime pairing: seek actual lift/prime/twist and a certified matching projected submatrix. Reusable: scale triage of integral volume certificates and normalization bookkeeping, requiring full integral gauge and determinant proof for any new bound.
