# JS — uniform exceptional-prime aggregate with full-mark support

Dec 28 10:00 ET. Extends b90598aaba7f12b46fdcbbf21b6733da22dfda1c and the prior exact marked-place level index contraction. Conditional, source-dependent mathematical reduction, not a fresh Lean replay, actual Hecke matrix evaluation, or independent RH proof. Reconstructed benchmark 1048.26974 vs 2 remains unchanged.

## 1. Count full marks without enumerating places
Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207, MarkOperator.lean: exists_orbit_of_mem_aPlaces, h_exponent, T.card_isEven_add_self, and LocalDivisibility.lean: full-mark description, IsMarked.mul_sum_heckeScalingExponent_le_loss, IsMarked.isOntoUpToColength_prod_scaledHeckeOperator_pow, exists_colengthDvd_gaugeLe_compositeLift and exists_err_gaugeLe_compositeLift. The full mark chooses one prime of each conjugate pair induced by the a-places; the orbit associated to a marked prime consists exactly of the a-places inducing it or its conjugate. These orbits partition the a-places; their sizes N_l are even, and the scaling exponent is A_l=a*N_l/2. Thus writing H=#aPlaces gives sum_l A_l=aH/2 and #Lambda<=H/2. No assumption of one orbit for all primes. The source identity f=H*phi(q0) now retains the same degree factor as the level branch.

## 2. Uniform explicit local index ceiling
Use the preceding conditional refined local bound with r=ceil(log_p m), o in [1,r], P=p^o, k>=max(2r,r^2 m), theta=1/(m² f):
 E_p <= sum_l A_l*(p^(1-r)+2/r+epsilon_l)/p + j_p/(mf)*sum_l eta_l,
 epsilon_l=4theta^5/(k³ N_l^9 o^4 P^r),
 eta_l=60theta^4/(k N_l^7 o^4 P^r),
 j_p=ceil(2mfa/p).
The source supplies p>=13, N_l>=2, f>=N_l>=2 and k>=2; theta<=1/2. Therefore epsilon<=4/(32*8*512*13), eta<=60/(16*2*128*13), and p^(1-r)+2/r<=3. Since p<x1<a, j_p<=2mfa/p+1 and p/(2mfa)<=1/2. Summing the full marks yields
 E_p/(fa/p) <= (H/f)*[ (3+epsilon_max)/2 + (1+p/(2mfa))*eta_max ]
             < 1.51/phi(q0).
This is uniform over all source exceptional primes, with no candidate p=535919 specialization or enumeration. Nonexceptional small primes and split/large primes have zero index cost in the same source theorem; level N remains a separate branch. Gauges unchanged, and the intersection with integral ramified forms uses the same colength comap as the source.

## 3. Actual global index budget in the split-loss route
Sum only over exceptional primes p<x1; use the already proved elementary estimate sum_{p<x1} log(p)/p <= log(x1)+3 = L+3. With the exact level contribution <=mHb log N, m²<=4x, a=xb and log N<=24mB+sqrt(B), B=log b, x>=B^100, we obtain
 E_I/(fa) <= [1.51*(L+3) + 96 B + 2/B^(99/2)] / phi(q0).
For the fixed q0=18480, phi=3840, and B>=10^6, L^6<=B, put t=B^(1/6)>=10. The non-leading contribution is <=0.0004*(t+3)+2/(3840*t^297) <=0.00052t+0.0001t < t^6/10^8. Consequently
 E_I <= 0.02500001 faB.
This tightens the older 0.026faB bound by about 3.85%, not by orders of magnitude: the level term 0.025faB already dominates. The prior gauge cap 240faB and all remaining terms are unchanged; do not substitute this index cost for the combined gauge-and-index loss. The original source shared err interface needs the previously separated index/gauge wrapper. Not a compiled theorem replacement. The separate conservative endgame coefficient and the reconstructed benchmark are not thereby solved.

Validation: 1,440 exact integer cross-multiplications of the local rational bound over p=13,17,31,535919, r=1..5, o<=r, even N and several m,f; 4,991 exact scale checks at integer t=10..5000 against a weaker upper bound on the residual. Zero violations. These are numerical regression checks of the analytic estimates, not actual prime-dependent Hecke data. The inequalities and full-mark orbit partition give the general derivation under source hypotheses. Removing individual orbit and prime enumeration is a symbolic shortcut, not a measured speedup. The same support-count technique is reusable for other dimension-weighted operations with disjoint orbit partitions.

Next: do not spend more time tuning this aggregate; the level cost now almost entirely dominates it. Return to the smallest missing genuine pairing/denominator certificate, or test a separate source reduction. No independent RH proof or fresh Lean replay.
