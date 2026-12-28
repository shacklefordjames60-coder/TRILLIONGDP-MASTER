# JS — carry refined endpoint loss through the actual marked-operator product

Dec 28 09:30 ET. Extends e63f67ae70472b5acddd9657b0de849e373d3c6a and 76a1852c92ac5ed5c81c7cb192b5331bfaea893b. Source-dependent conditional analytic strengthening. Not a new measured genuine Hecke matrix, a fresh Lean replay, an independent RH proof, or a change in the separate reconstructed benchmark 1048.26974 vs 2.

Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207: newly checked MarkOperator.lean (isLargeDegree_of_le_card, three_mul_divisorConstant_le, IsMarked.isOntoUpToColength_scaledHeckeOperator), HeckeEdges.lean (isOntoUpToColength_scaledHeckeOperator_of_frobeniusCycle), LocalDivisibility.lean (IsMarked.isOntoUpToColength_prod_scaledHeckeOperator_pow, mul_sum_heckeScalingExponent_le_loss). All existing source level, pairing, orbit, large-degree and mark hypotheses retained.

## 1. Actual source rank restriction invalidates extrapolation from balanced example

The actual source uses r=ceil(log_p m) and establishes r²*m<=k in three_mul_divisorConstant_le, where m is the number of lifts, k the rank, and p the prime. Thus for candidate p=535919,r=18, m>p^17 and k>324 p^17, approximately 8.0395e99. The illustrative k=36 example from 08:30 is NOT an admissible rank for this candidate! It remains a valid chart identity, not a source numerical gain at k=36. For orientation only, at the lower-rank boundary k=324*(p^17+1) the exact disjoint-chart optimizer selects (s,t)=(10,1), about 1.63636x improvement over D_star; at k=324*p^18 the same pair gives 1.63632x. Actual k is not instantiated and can be greater still. Do not apply either illustrative factor globally; use the exact C_opt or a uniform bound.

## 2. Source-parameter uniform loss bound independent of actual k

For a mark l use its orbit length N, o=o0(p)>=1, P=p^o, A_l=N*a/2 (source h_exponent and alternating parity), theta=1/(m² f), degree a. Source assumptions give m<=p^r and k>=r²m. The previous exact parity bound, valid even without the optimized two-chart choice, satisfies
 D_star / (A_l/(m p)) = ((k-2r)/k) m p/P^(2r) + 2r m p/(kP)
                      <= p^(1-r)+2/r.
The sharper D_opt<=D_star therefore satisfies the same uniform cap. The old MarkOperator bound used 3D <=12 A_l/(m p).

Generalize the split-slack calculation to o>=1: c0=k² o N, scalar correction c2=2 o k² N², t=15 o k³ N². Since a >= (Nk log q/theta)^5 P^(3r) >= N^10 k^5 o^5 P^(3r)/theta^5 (log p>1 in this source),
 c2 / (A_l/(m p)) <= 4 theta^5/(k³ N^9 o^4 P^r), using m p<=P^(2r);
 delta/theta <= 60 theta^4/(k N^7 o^4 P^r), by the same A/(1-A) volume derivation.
These are algebraic consequences of the unchanged source degree constraint. Define epsilon_l=4 theta^5/(k³ N^9 o^4 P^r) and eta_l=60 theta^4/(k N^7 o^4 P^r).

## 3. Explicit transfer through the actual source product

HeckeEdges builds the intertwining h_lift and dimension equality and calls elementary_divisors. The same h_lift transfers the revised bound without altering the operator. Thus each marked operator modulo p^j has certified conditional colength per source dimension at most
 cost_l <= [p^(1-r)+2/r+epsilon_l] A_l/(m p) + eta_l theta j.
LocalDivisibility constructs Y^m as m concatenated copies of the list of marked operators and uses IsOntoUpToColength.prod. With j=collisionExponent(p)=ceil(2mfa/p), the exponent per dimension of the SAME module Y^m M+p^j M is
 E_p <= (1/p) sum_l A_l[p^(1-r)+2/r+epsilon_l] + (j/(m f)) sum_l eta_l.
The gauge/jet terms for that module are separate, unchanged. This genuinely reaches the marked-product colength interface; does not assert a change to original compiled theorems.

## 4. Candidate one-orbit specialization

Condition on previously identified full marked orbit N=T=2^7216*3^13, o=1, |Lambda|=1, f=3840T. Then A_l/(fa)=1/7680 exactly. Normalize E_p by fa/p:
 E_p/(fa/p) <= [p^(-17)+1/9+epsilon_l]/7680 + eta_l*(2/f + p/(m f² a)).
Since a>=p and N>2^7236, both p^(-17) and epsilon_l are <10^-6 and eta_l<10^-9 by the displayed exact bounds. Thus this normalized candidate colength term is strictly <1/69000 (dominant constant 1/69120). Compare to the source's pre-inflation loose 14fa/p+1/m: this one index-allowance term is tightened by more than 966,000-fold, CONDITIONAL on the same one-orbit source setup. The other primes, the separate gauge costs, levels, denominators and global inequalities are not thereby solved. In particular the 1048.26974 vs 2 reconstructed grid is not this cost and does not change.

720 exact rational comparisons (p=13,17,31,535919; r=1..5, o<=r, several N and m) validate the uniform fixed-cost and scalar/slack inequalities using a conservative algebraic degree floor; these fixtures do not meet or verify every source hypothesis. Exact 136-pair optimization at the two illustrative rank scales, and exact final rational inequality for the candidate coefficient. Reusable result: retain marked-place weights and coefficient bounds through multiplicative operator products without constructing the full matrix.

Next: trace this local E_p into the actual summed global divisibility loss, including other exceptional primes and the unaffected gauge/denominator terms. Preserve exact source dimensions and do not confuse a bound for ONE candidate with a proof over all required primes.
