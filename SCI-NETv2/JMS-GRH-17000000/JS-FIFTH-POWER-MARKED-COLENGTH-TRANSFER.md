# JS — retain fifth power of exceptional allowance through marked-operator colength

Status: source-derived mathematical improvement with a small explicit proof-interface change, not a new formal replay, real Hecke pairing, or independent RH proof. Separate reconstructed benchmark remains 1048.26974 vs 2.

Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207; ElementaryDivisorTheorem.lean mul_log_pow_mul_le (around line 524), mul_defectThreshold_le_mul_degree, exists_isEdgeCondition, exists_colengthDvd_range_pairingMap_mul_edgeRestriction and elementary_divisors; HeckeEdges.lean isOntoUpToColength_scaledHeckeOperator_of_frobeniusCycle; MarkOperator.lean isLargeDegree_of_le_card and IsMarked.isOntoUpToColength_scaledHeckeOperator; LocalDivisibility.lean mul_sum_heckeScalingExponent_le_loss and IsMarked.isOntoUpToColength_prod_scaledHeckeOperator_pow. Continues dd0b1082fb60702edd478a58c791aa17c7e01465.

## 1. Stronger allowance without the new sector construction

Keep the original IsLargeDegree k n r theta0, original pairing, original invariant average, original precision c and original endpoints. Put u=N*k*log(q), 0<theta0<=1. Its degree hypothesis is (u/theta0)^5 P^(3r)<=n. The source lemma mul_log_pow_mul_le literally proves u^5 P^(3r)<=theta0^5*n, then weakens theta0^5 to theta0. Retain that intermediate inequality. The next source lemma's chain proves
  8*N*k*defectThreshold(k,c)*P^(2r) <= u^5 P^(3r).
Therefore 8*N*k*defectThreshold(k,c)*P^(2r) <= theta0^5*n.
This is the dimension-count antecedent with theta1=theta0^5, and theta1<=1. There is no need to construct IsLargeDegree theta1; doing so may fail.

Minimal proof patch (Lean-style sketch, uncompiled): copy mul_log_pow_mul_le with result theta0^5*n and stop after the line grw [h_large.le_degree]; copy mul_defectThreshold_le_mul_degree with that stronger terminal line. In exists_isEdgeCondition keep h_large at theta0 but set IsEdgeCondition r c (theta0^5) and pass pow_le_one₀ h_large.proportion_pos.le h_large.proportion_le_one to index_mul_finrank_defectConditions_le. Keep all other size and positivity lemmas at theta0. The existing generator lemma accepts arbitrary theta carried by IsEdgeCondition; keep its actual precision and scalar. Final colength uses the same endpoint and c2<=2 c_div argument, but #s<=theta0^5*dimension. Thus obtain
  colength exponent <= (3*c_div + theta0^5*j) * dimension
under exactly the already verified upstream IsLargeDegree theta0 assumptions, with no new arithmetic-parameter restriction. The formal statements need corresponding updated parameters; not a claim existing Lean has certified the modified statement.

## 2. Through actual source marked-prime transport

HeckeEdges.lean uses h_size outside elementary_divisors only for r<k (from its block positivity and size); changing the conclusion's theta coefficient leaves the edge coordinates, local rational parts, factorization, off-mark matrices and final transport unchanged. MarkOperator.lean obtains h_large at theta0=1/(m² f), with its actual Frobenius-cycle inputs and field-size assumptions. It bounds 3*c_div<=12*A_l/(m*p) as before. Hence the proposed sharpened per-marked-place bound is
  12*A_l/(m*p) + j/(m^10*f^5),
where A_l=a times the number of a-places inducing l. Original independent numerical parameters and actual orbit choices are preserved. This makes the previous 3:30 local primitive interface useful for actual source-shaped parameters without requiring the revised block-sector construction.

For the product Y^m at collision precision j=ceil(2*m*f*a/p), sum the improved cost. Using sum A_l<=fa, |Lambda|<=f, and j<=2*m*f*a/p+1 exactly as source LocalDivisibility.lean gives
  m Σ_l [12*A_l/(m*p) + theta0^5*j]
    <= 12*fa/p + (2*fa/p + 1/m)/(m² f)^4.
Old intermediate cap was 14*fa/p + 1/m. Only the collision-truncation contribution changes. For the illustrative m=128, f=400 the multiplier is 5.4210108624e-28. For candidate m=2^328 and merely f>=1, it is <=2^-2624 < 10^-789, conditional on actual admissible source inputs. This is not a new real Hecke-matrix measurement.

5,760 exact rational aggregate comparisons over varied p,m,f,a, marked counts and scaling sums; zero violations, 5,568 strict improvements of the intermediate upper bound. In addition, the power-retention is directly visible in the pinned source lemma itself, not inferred from the finite cases.

## 3. Global boundary: separate colength and gauge costs

LocalDivisibility.lean uses D.loss p in separate weak-chain and gauge estimates (e.g. lines 193-282, 386-398), not only in the marked colength sum. The exceptional branch of exists_colengthDvd_gaugeLe_compositeLift currently accepts the index proof with a coarser 2*loss allowance and the full-mark gauge proof separately. It is legitimate to strengthen the index side while keeping the gauge side unchanged, but it is NOT legitimate to globally replace D.loss or allowedLoss by the smaller colength expression. Need trace all downstream consumers of the separate colength estimate and gauge allowance and determine whether the global bound can be separated without changing gain. Do not claim a 789-order improvement to the RH benchmark or a proof.

Reusable technique: exact retention of higher-order error factors while preserving the upstream existence hypotheses. It can reduce overconservative truncated-index estimates for certified p-adic linear algebra; no measured real runtime. Next: inspect the consumer of exists_colengthDvd_gaugeLe_compositeLift and attempt a split index/gauge bound rather than further tuning denominators.
