# JS-SOURCE-SPLIT-DENOMINATOR-BUDGET

2026-12-28 23:00 ET. Follows JS-POSITIVE-FACTOR-SOURCE-SCALE-OBSTRUCTION (983e1190c11166570b85b1d1baacbdd905ae08bf), which ruled out isolated scalar optimization as dominant arch-height reduction. This checkpoint retains intermediate bounds discarded by the source's coarse budget packaging. It is a source-dependent symbolic derivation, not a fresh Lean build or an independent RH proof.

Pinned upstream 7debf309b516d638efd26ab3da8f8975bae00ac5. Use the following source lemmas:
- src/New/Congruences/FitTwistsExist.lean: sum_clearingBound_add_padicValNat_le (lines 247-269), isNegligible_twistError, isNegligible_denominatorError, isNegligible_padicValNat_card_stdClasses; exists_mFoldTwist_hasDenominatorsLe (especially lines 520-533), exists_isRegularFamily.
- src/New/Determinant/Twist/FitTwists.lean: denominatorBudget, ClearsProjection, HasDenominatorsLe, IsDenominatorBound.
- src/New/OneLift/HeckeValues/AlgebraicPartSize.lean: log_norm_map_integralAlgebraicPart_div_le and heightLe_norm_trivialLift_sq.
- src/New/OneLift/HeckeValues/TwistedValueHeights.lean: heightLe_inner_starProjection_trivialLift, heightLe_inv_ratio_mainPairHeightBound, heightLe_inv_heckeValueProd_div_of_mainPair.
- src/New/OneLift/LiftVolumeHeight.lean: heightLe_det_liftCompression_ratio and heightLe_liftDeterminant_ratio.
- src/New/Reduction/Data/Magnitudes.lean: m,r magnitude bounds and scale_inequalities_small; src/New/UpperBound/Objects/LiftChains.lean: log_chosenGroupOrder_le.

Let L=log b, A=f m b L², B=denominatorBudget=f x b L³/(m k), E0=x^33+8f, C=f m b/k+3 x^34, and h=directionAmount. Avoid using E0 as an operator idempotent. Source has m<=2 sqrt(x), r<=3 x^5, k=r+1-m <=r, t=5r. In FitTwistsExist the actual uniform prime-sum upper bound before absorbing all costs into B is
  Bp=4*10^6 exp(180) (f m b L/k) + (1+2t)x^999 + x^4000 + x^32;
  Bl=Bp+x^30.
The chosenGroupOrder log bound was substituted from LiftChains. The exact local projection certificate is already built at clearingBound(l)*log l, while the main-pair line additionally pays v_l(class number of U(1))*log l. The latter is not required for projection: the source adds it only to fit both into one HasDenominatorsLe field. All inequalities above hold for every finite set of primes. The same constructed twist family can therefore retain separate projection budget Bp and line budget Bl, without changing the choice of twist or proving another Selmer bound. For a generic abstract IsRegularFamily witness, this strengthening is not automatic; retain the stronger construction before packaging.

In AlgebraicPartSize the source has the exact pre-absorption estimate log |sigma(emptyRowMultiplier)| <= x^33+8f - sum_tau jetSize(weight_tau), with no prime loss. Replacing only the final large B by E0 is valid with the same multiplier. Combining with the line bound and the two test embeddings and the ramified ratio gives main-pair height <= E0+Bl+2C+2x1-h rather than 2B+2C+2x1-h. The Hecke product uses k main-pair powers (k/2 squared) and 10m ramified powers. The comparison determinant uses r Bp rather than r B. Thus the sharpened per-dimension intermediate lift height is
  3A + r Bp + 10m x1 + k(E0+Bl+2C+2x1-h).
Subtracting this from the old unabsorbed source expression yields exactly
  r(B-Bp)+k(2B-Bl-E0).
This is source proof plumbing that requires strengthening the existential witness and replaying the dependent height lemmas; no new numerical global benchmark is asserted.

## Uniform size comparison
Using m²<=4x, mk<=6x^5.5, t<=15x^5, f>=1, L>=1, the non-main terms of Bl are <=34 x^4000, so
 Bl/B <= 16,000,000 exp(180)/L² + 204 x^(-95995.5)
since source scales imply b>=x^100000. Also E0/B <= 54 x^(-99962.5). Source log b>=exp(6400), x>=exp(640000). Since 16,000,000<2^24 and exp(1)>2, first term <2^(-12596), remaining term <2^(-12596); hence Bl/B<2^(-12595), and Bp<=Bl. E0/B is even smaller. This dramatically reduces these particular *coarse allowance terms*, not the actual measured Hecke loss, not the whole global bound. The dominant source final target also contains k L B and directionAmount; a tighter determinant estimate must be propagated before making any conclusion about the global certificate. Source main-pair and projection estimates rely on regular twists / Selmer/Hecke results and cannot be treated as independent establishment of those results.

Validation: exact integer coefficient checks on 23 valid magnitude endpoint tuples; 2,232 exact symbolic difference comparisons on finite parameter fixtures with zero disagreements. The real-domain inequalities were derived symbolically; fixture checks are not genuine Hecke data. No massive grid computation is needed for this step. No actual local projection/pairing matrix, admissible numerical data or fresh Lean replay obtained. Reconstructed benchmark 1048.26974 versus target 2 unchanged. Next: trace the final lift chain telescoping/height bound and identify whether substituting the sharper budget can reduce the actual controlling global inequality (not merely improve an already nonbinding estimate); if not, use the concrete Hecke witness obstruction. Reuse: separating coupled denominator provenance and eliminating artificial budget padding in certificate pipelines.
