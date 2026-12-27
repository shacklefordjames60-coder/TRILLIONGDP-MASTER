# JS — exceptional-support global index cap

Status: source-dependent endgame budget refinement using original source colength, separate gauge error, and elementary prime sums. Not a new Lean replay, instantiated exceptional Hecke matrix, or independent RH proof. Separate reconstructed benchmark stays 1048.26974 against 2.

Predecessors 704701b2bde97cb174671ae30451a2c52eb0d7b3 (split error) and 5c6270280032e548a80974e2efdf2be0bb0dbcb0 (fifth-power collision term). Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207; LocalDivisibility.lean mul_sum_heckeScalingExponent_le_loss, exists_colengthDvd_gaugeLe_compositeLift; ShortAndEnough.lean indexLe_normalizedPoincare; MainInequality.lean star_inequality; fetched Reduction/Data/Sizes.lean (m_sq_mem_Icc, logX₁_pow_le_logB, x₁_pow_le_b, logB_pow_le_x), Reduction/Data/LevelAndTwists.lean (logLevelTarget_mem_Icc, log_N_mem_Icc_logLevelTarget).

## 1. Support and actual prime-specific index cap

Let B=log b, L=log x1, d0=m² f; distinguish level N from local Frobenius cycle length. Keep gauge error G=allowedLoss unchanged. In the original local divisibility proof the chosen submodule has zero index at every prime except exceptional small nonsplit primes and level N. At an exceptional p, before coarse inflation to loss p, the original LocalDivisibility aggregation explicitly gives 14fa/p+1/m. At N the original proof gives mfb. Thus take I(p) equal to this original upper bound on exceptional support, mfb at N, zero otherwise. No fifth-power or block-sector proof modification is needed for this step. If the fifth-power proof is later integrated, the exceptional expression may instead be 12fa/p+(2fa/p+1/m)/d0^4. Source support disjointness follows N>=x1.

For all n>=2, let Theta(n)=sum_{p<=n}log p. For powers two, the product of primes between 2^(j-1) and 2^j divides the central binomial coefficient, which is <=2^(2^j). Summing those logarithmic bounds and bounding n by the next power of 2 gives Theta(n)<=4n log2<3n. Also product p^floor(n/p) over primes p<=n divides n!, so
  sum_{p<=n} log(p)/p <= log(n!)/n + Theta(n)/n <= log(n)+3.
This proves the elementary weighted-prime estimate here rather than assuming a list of actual exceptional primes. Use n=floor(x1), enlarging support only for upper bounds.

The resulting global index error sum E_I=Σ_p I(p)log(p), or any finite subsum, satisfies
 E_I <= fa[14(L+3)] + 3x1/m + mfb log N.
With the new fifth-power coefficient the more precise conditional expression is
 E_I <= fa[(12+2/d0^4)(L+3)] + 3x1/(m*d0^4) + mfb log N.
Both keep the original level-N expense, not just the exceptional-prime term.

## 2. Actual source size bounds for level N

The source LevelAndTwists theorem gives log N <=24mB+sqrt(B). Sizes gives m²<=4x, B^100<=x, L^6<=B, x1<=b, and a=xb. All are actual source-size assumptions/results, not chosen model values. Thus
  mfb log N <= fa[24(m²/x)B + (m/x)sqrt(B)]
             <= fa[96B + 2 sqrt(B/x)]
             <= fa[96B + 2/B^(99/2)].
For B>=1, m,f>=1, x1<=b<=a, hence 3x1/m<=3fa and L<=B. Combining the *original* colength expression (without fifth-power requirement), obtain
 E_I <= fa[96B+14L+47] <= 157faB.
Compare source shared errorUnit=faB³: index error ratio at most 157/B². The gauge budget remains faB³. This captures the importance of removing nonexceptional-prime gauge charges from the index, and using the actual level-size inequality instead of absorbing the level cost into the same large envelope.

## 3. Endgame consequence

Let rho=f/(N-1)<=1/2, z=log(1+2b²)/B. The previous split-budget derivation gives indexPerDim<=5*log(1+2b²)*E_I/(1-rho). In the same original norm/covolume/gauge framework this implies the standalone source-dependent cap
 m*totalRemainder <= faB^4 * [4 + 1570 z/((1-rho) B²)]/(1-4/b²).
The index part is now O(B^-2) relative to faB^4; the archimedean loss term 4 remains. This is a symbolic improvement to the specific source endgame, not automatically composable with earlier separate smaller conditional envelopes. In the purely illustrative B=10^6, f/(N-1)<=1/2 case the index error ratio is <=1.57e-10 and the bracket's added index term <=6.3e-9 using z≈2. This is not the source's actual numerical data and not a global independent proof. The actual exceptional Hecke pairing, formal integration and source dependencies remain required.

Verification: 1,998 exact integer comparisons of prime-product/factorial divisibility bounds and primorial bound for n=2..1000, plus 217 exact scale-envelope comparisons with L^6<=B, no failures. The proofs are symbolic. No measured genuine-data runtime. The technique is reusable for sparse-support arithmetic error budgeting; it eliminates the need to enumerate every exceptional prime to establish this upper cap.

Next mode of attack: stop optimizing index below a negligible part of the budget; trace the archimedean/gauge contributions to the remaining 4faB⁴ term and identify which source assumptions are needed, while preserving independent pairing as the main unresolved certificate.
