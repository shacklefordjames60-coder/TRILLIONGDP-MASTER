# JS — parity-resolved aggregate defect-volume slack

Dec 28 06:30 ET. Source-dependent analytic refinement continuing 42ae5423c1896975ad527ce2ab85ceb1c69ca56d. Not a full genuine Hecke rank, reconstructed benchmark improvement, or independent RH proof. No fresh Lean replay. Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207, DefectCount.lean (exists_mem_defectCone_sum_le, finrank_defectConditions_mul_pow_le, prod_mul_volume_defectCone_inter_degreeSlab, index_mul_finrank_defectConditions_le); ElementaryDivisorTheorem.lean (exists_isEdgeCondition).

## 1. Keep the original shift instead of maximizing every letter

Let k>=2, 1<=r<k, N positive even, P>=2, n positive integer and t>=2(k+1). Let W=binom(n+k-1,k-1)^N, S the source bounded-defect space at threshold 3t, and I the source parahoric index. Write Q=P^(2r). The source shift is explicit: mu_b=P^(2(r-1-b)) for 0<=b<r, zero otherwise; sigma_(b,s)=(P²-1)mu_b for even letters and zero for odd letters. Thus the shift degree is EXACTLY Q-1 on the N/2 even letters and zero on the N/2 odd letters. It is integral, nonnegative and obeys the existing defect inequalities.

Use that sigma directly in the source power-packing injection and lattice-to-volume limit. The same flag cancellation gives I dim S <= volume(degreeSlab k D) with
  D_even=n+u, u=k+1+4t(Q-1),
  D_odd=n+v, v=k+1.
This retains the degree asymmetry discarded by the source's uniform maximum n+4tQ. No change to flags, packing, pairing or source congruences.

## 2. Exact volume and a rational sufficient bound

For one slab the volume is V_k(D)=(D^k-(D-1)^k)/k! by simplex slicing (D>=1). Thus the full ratio I dim S / W is bounded by the exact expression
  R = [ ( (n+u)^k-(n+u-1)^k ) ( (n+v)^k-(n+v-1)^k )
        / ( k² product_(j=1..k-1)(n+j)^2 ) ]^(N/2).
The product denominator comes from the exact monomial count, not n^(k-1)/(k-1)!.

For a compact symbolic estimate use V_k(D)<=D^(k-1)/(k-1)! and binom(n+k-1,k-1)>=n^(k-1)/(k-1)!. Then
  R <= [(1+u/n)(1+v/n)]^(N(k-1)/2)
    <= exp(A), A=N(k-1)(u+v)/(2n).
For 0<=A<1, exp(A)<=1/(1-A) by the power series, giving
  I dim S <= (1+theta_new) W, theta_new=A/(1-A).

The existing sufficient parameter is theta_old=8NktQ/n. Since t>=2(k+1), u+v=4tQ-4t+2(k+1)<=4tQ. Therefore A<=theta_old*(k-1)/(4k)<=theta_old/4. If theta_old<=1, theta_new<=theta_old/(4-theta_old)<=theta_old/3; as theta_old tends to zero the improvement approaches fourfold or better. This reduces the proved source aggregate dimension *slack*, not the dimension itself by a factor of three. More generally for any desired 0<theta<=1, A<=theta/(1+theta) is a sufficient volume condition replacing this one subcondition.

## 3. Scope and validation

The source exists_isEdgeCondition calls the volume lemma with t=defectThreshold(k,c)=3kc, c=5k²N² in the P=p setup, and other large-degree hypotheses. The revised bound supplies a smaller dimension slack for the same S without requiring a new pairing. It does NOT automatically relax the other IsLargeDegree assumptions, obtain the genuine global operator, or improve the separate 1048.26974 vs 2 reconstructed benchmark. In particular the downstream bound must be re-derived with the reduced local slack before claiming a global improvement.

Exact BigInt checks: 6,912 combinations of P=2,3,5,7, k=2..9, r=1..k-1, N=2,4,6,8, t=2(k+1) times 1,2,5 and n=8NktQ times 1,2,10,100; all exact slab ratios satisfied R<=1/(1-A), A<=theta_old/4, theta_new<=theta_old/3 and R<1+theta_old. 3,264 exact shift recurrence checks mu_b=P²mu_(b+1)+1_(b=r-1). General inequalities above establish the analytic result; tests are finite checks, not actual source operator validation. Reusable method: parity-specific product volume bounds for alternating Frobenius coordinates, avoiding enumeration of monomials or enormous matrix construction.

Next: trace the precise use of theta in the elementary-divisor/global endpoint argument. Test whether substituting the sharpened local slack changes the genuine source loss or whether other conditions dominate; do not treat reduction in this one term as an improvement in the reconstructed grid.
