# Candidate common-error bound without the log-squared gauge padding

The pinned [JetExponent.lean L504–548](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/JetExponent.lean#L504-L548) proves le_divisibilityBound. Its proof introduces u=a/(pm); the per-place comparison costs 2u, the predicted-divisibility comparison another 2u, and the explicit logarithmic term u. It then replaces 5u by logB²*u. Keep the pre-padding expression instead. For lift i<m and set S:
 D_i(S)≥gain/m−collisionSum(p,S)+v*|aPlaces∩S|*a/x1−5fa/(mp).
At exceptional nonsplit p, v=piPrimeValuation=1 and a full mark kills collisionSum(p,S). The [MarkedPrimes.lean L523–548](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L523-L548) proof establishes per-place h_place:
 r*lowColumns(i,σ) ≤ a/(pm)+1_{σ∈aPlaces} a/x1
for σ inducing the mark, before replacing it with a loss/m bound. Sum this just over σ∈S. By liftLoss and the marked-chain theorem from ValuationAtNonSplitPrimes, the explicit gauge loss is
 V=gain+sum_i (|Λ|ν +r sum_{σ∈S}lowColumns(i,σ)−D_i(S))
   ≤ m|Λ|ν+|S| a/p+5fa/p
   ≤ m|Λ|ν+6fa/p,
where ν=transferExponent p. The marked surplus terms cancel with opposite signs. This is the pinned (padded-transfer) ν, not a stronger unstated transfer estimate.

Unmarked loss U=gain−sum_i D_i(empty)≤m*collisionSum(p,empty)+5fa/p. Retain the source cutoff j=ceil(2mfa/p); its own collisionSum≤2fa/p proves U−j≤5fa/p. Thus both branches of S_j have gauge loss ≤m|Λ|ν+6fa/p.

For p=535919 and singleton candidate |Λ|=1, f=3840T, A=aT/2, T even≥2, m,a≥1, the refined colength C≤4(1+ε)A/p+2a/p+1/(mf), from the prior checkpoints. Normalizing by fa/p:
 C/(fa/p)≤2(1+ε)/3840 + 2/f + p/(m f² a)
 ≤2(1+ε)/3840 + 2/7680 +535919/7680² < 0.01.
Here ε=2/675103595328. Hence C is dominated by the improved gauge envelope; a valid common **candidate** local error is E=6fa/p+mν. Unlike the earlier colength-only refinement, this also removes the explicit logB² padding from these two gauge estimates. Relative to 2*loss(p) for exceptional p, E/(2loss(p))≤[6+mpν/(fa)]/[2logB²]. The transfer term must still be evaluated and may not be silently omitted. This relies on source inequalities and has not been replayed in Lean.

Exact arithmetic: 112 parameter combinations T=2,4,6,12,24,48,96; m=1,24,100,10000; a=1,1000,10^6,10^15. 224 checks for colength domination and collision cutoff; the largest normalized local colength in that grid was 0.00960692. The universal bound above follows by monotonicity, independent of the synthetic grid. Candidate data and global aggregation are not established by these tests.

Next compute or bound mν/(fa/p) from actual source magnitudes and track all primes and the separate level-N contribution. Do not scale the unrelated global 1048.26974 figure without its original terms. No independent RH proof.
