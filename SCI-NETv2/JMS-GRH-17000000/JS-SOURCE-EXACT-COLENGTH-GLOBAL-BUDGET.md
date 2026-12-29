# JS-SOURCE-EXACT-COLENGTH-GLOBAL-BUDGET

2026-12-29 00:30 ET. Follows JS-SOURCE-SHIFTED-SPREAD-COVERAGE (1aa1e54cdee8a2e67b762ea26a9a0c94386ab032). Source-dependent strengthening of the global error upper bound, not an independent proof, a fresh Lean verification, or a changed numerical Hecke benchmark.

Pinned upstream leanprover-community/riemann-hypothesis 7debf309b516d638efd26ab3da8f8975bae00ac5:
- src/New/UpperBound/Divisibility/LocalDivisibility.lean: IsMarked.mul_sum_heckeScalingExponent_le_loss, IsMarked.isOntoUpToColength_prod_scaledHeckeOperator_pow, exists_colengthDvd_gaugeLe_compositeLift_of_isExceptional, exists_colengthDvd_gaugeLe_compositeLift_at_N, exists_colengthDvd_gaugeLe_compositeLift. The concrete witness is cheaper than the advertised allowedLoss bound.
- src/New/UpperBound/Size/Estimates.lean: allowedLoss, sum_allowedLoss_mul_log_le (proof supplies log(x1)^6<=log b, m²<=4x, log N<=30m log b).
- src/New/Reduction/ShortAndEnough.lean: indexLe_of_mem_image_normalizedPoincare and indexLe_normalizedPoincare. Keep the existing colength pushforward and union arguments, changing only the bound on the very same witnesses.

Let n_s be the dimension of all source forms, r_s>0 the ramified source dimension, d the target dimension, L=log b>=128, a=xb, E=f a L³, F=f a L⁴. All other letters follow pinned source.

## Retain actual witness cost, not the gauge allowance
For exceptional small nonsplit p, let A_l=heckeScalingExponent l over a full mark Lambda. The source product proof first obtains the colength upper bound
  n_s m sum_{l in Lambda} [12 A_l/(m p) + j_p/(m² f)]
where j_p=ceil(2mfa/p), sum A_l<=af and |Lambda|<=f. Before absorbing it into loss(p), the source explicitly bounds the per-dimension cost by
  e(p)=14fa/p+1/m.
This inequality leaves the very same constructed submodule and gauge bound intact.

For the level prime p=N, the actual witness has exponent <=n_s m f b before being inflated to n_s*allowedLoss(N). Set e(N)=m f b. The remaining branch uses the entire integral source module and witness exponent zero, so e(p)=0 there. The level prime is outside the small nonsplit range. In particular e is nonnegative and this is a refinement of the index budget only; do NOT replace allowedLoss by e in the divisibility or gauge requirements.

Source ShortAndEnough uses TwistedLattice.indexLe_of_colengthDvd with witness exponents j_p. For any finite prime set U, the same proof can use n_s e(p), because the exact witness above meets that bound. All restrictions, maps, and integral vectors are unchanged. No need to charge full allowedLoss or use n_s<=2r_s.

## Aggregate without enumerating primes
Put X=x1, H=log X>0. By the pinned loss proof, H^6<=L, m²<=4x, log N<=30mL. Thus H<=L^(1/6)<=L and X<=b<=a (x>=1). Bounding over all integers 2..floor X, not just exceptional primes:
  sum log p/p <= H * (1+H) <=2 L^(1/3).
The first inequality is the elementary harmonic sum bound, and the second holds for L>=1. Further,
  sum log p / m <= X H/m <= a L <= f a L.
At the level prime the contribution is
  m f b log N <=30m² f b L <=120 f a L.
Therefore the per-source-dimension weighted index budget is bounded by
  J=sum e(p)log p <=28 f a L^(1/3)+121 f a L <=149 f a L.
The sum over any finite U is also bounded by J. This requires no actual prime grid or matrix enumeration, but depends on the pinned source's symbolic local witnesses and scale inequalities.

## Match coverage cost directly to the full source dimension
The preceding shifted spread proof gave gain>=n_s(delta-h)/2, where delta is missing target share and h=3/(8b²)+2b^-8. Use q=n_s/(2d), not r_s/(2d), in that proof. As before n_s<=9d/4 and target threshold tau=4/b² satisfies tau-h>=1/b². If q<1, ceiling the exponential stopping count gives #translates*n_s <= (4L+3)d; if q>=1, one step suffices and costs at most 9d/4. This proves the same target coverage with a full-source cost directly aligned to the improved witness budget. The normalized maps have the same ranges as before, and the source product of short form images is unchanged.

The index per target dimension is now I<= (4L+3)J, so
  2I/F <=1192/L²+894/L³.
Retain the earlier error estimates S/F<=5/L and H_lower/F<=9/L, alpha>=1-1/L. In the product-formula recombination discard only the nonpositive main term:
  mR/F <=5/L+(9/L+1192/L²+894/L³)/(1-1/L).
For L>=128 this positive expression is decreasing, and at 128 it is 0.183685062438...<1/5. Thus the revised explicit intermediate bound is mR<=F/5 instead of 17F from the midnight refinement or 56F in the original upper estimate. The reduction is 98.82% relative to 17 and 99.64% relative to 56. Importantly the normalized index charge now decays as O(L^-2), whereas previously it was O(1); the remaining terms are O(L^-1) in this source-level bound.

Validation: 4096 exact integer cross-multiplications of the marked-product witness cost (synthetic admissible dimensions, ceiling and arbitrary integer p), 4096 dimension-ratio checks, 4096 integer-root aggregate regressions, 4096 final coefficient checks for L=128..4223. Total 16,384, no discrepancies. Analytic inequalities cover real admissible scales; these tests are not an actual Hecke witness, a new proof replay or a benchmark runtime.

This eliminates a large overcount in the source upper-bound chain and can reuse the exact witness at each place without enumerating all primes. The original upstream final theorem already absorbs its weaker error into L; this sharper conditional intermediate bound does not certify independent RH. Reconstructed benchmark remains 1048.26974 versus 2. Next: inspect what remains in H_lower (notably the actual level and completion charges) and, more importantly, separate which local witness inequalities must be derived independently from the pinned source before any independent certification. Do not repeatedly refine constants if the actual exceptional-prime pairing is still unavailable.
