# JS-SOURCE-PARITY-EXACT-DEFECT-VOLUME

2026-12-29 03:30 ET. Follows JS-SOURCE-DECOUPLED-DEFECT-NEAR-INVERSE (1e8ed0399eb02e33d9ec3ca9e0f4355a8eaad26a). New source-specific parity and exact slab-volume upper bound. Applies with the original averaging scale, with additional conditional improvement if the sector normalization is formalized. No fresh Lean replay, actual Hecke witness or independent RH proof.

Pinned leanprover-community/riemann-hypothesis 7debf309b516d638efd26ab3da8f8975bae00ac5, src/New/UpperBound/ElementaryDivisors/DefectCount.lean:
exists_mem_defectCone_sum_le, div_mem_defectCone_inter_degreeSlab, finrank_defectConditions_mul_pow_le, exists_finrank_defectConditions_le_volume, volume_sum_mem_Icc_le, volume_degreeSlab_le, prod_mul_volume_defectCone_inter_degreeSlab, index_mul_finrank_defectConditions_le; and ElementaryDivisorTheorem.lean as in prior checkpoint.

## Preserve the actual parity of the source shift
The explicit witness inside exists_mem_defectCone_sum_le is mu_b=P^(2(r-1-b)) for b<r and zero otherwise. It constructs sigma=(P^2-1)*mu on even letters, zero on odd letters. Its sum is exactly P^(2r)-1 on even letters and zero on odd letters. Source defect values are P^2 mu_(b+1)-mu_b at even letters and P(mu_(b+1)-mu_b) at odd letters. At the marked root b=r-1 these are <=-1 and at all other simple roots <=0. Hence we can use this exact witness rather than bounding every letter by the maximal degree shift.

The packed translated exponent bound in div_mem_defectCone_inter_degreeSlab is already 3t+2(k+1), weakened in source to 4t because t>=2(k+1). Take h=3t+2(k+1), an integer <=4t, as the shift factor. The packing proof uses the integral shift h*sigma and its exact inverse to recover coefficients; replacing 4t by h requires reparameterizing its lemmas but no new coefficient estimate. Since N is even, the exact slab degree upper endpoints are
    D0=n+k+1, D1=n+k+1+h*(P^(2r)-1)
each occurring N/2 times. This retains source flag and lattice injectivity/volume limit arguments. To avoid even changing the shift, h=4t gives a still-improved parity-only bound. Formal replay of the sharpened source lemmas remains pending.

## Integrate the slab density rather than bound it by its maximum
For k nonnegative coordinates whose sum lies in [D-1,D], D>=1, the exact volume is V(D)=(D^k-(D-1)^k)/k!, obtained by integrating the same s^(k-1)/(k-1)! density used in the pinned source. Fubini gives the product of the single-letter volumes; the source flag index times cone fraction cancels as before. The exact number of degree-n monomials is M=binom(n+k-1,k-1). Thus a proposed source-derived exceptional proportion is
    theta_vol = [V(D0)*V(D1)/M^2]^(N/2)-1
rather than theta_eff=8*N*k*t*P^(2r)/n, with t=3kc. All quantities in theta_vol are rational; no floating-point exponent subtraction is required. For D0>=n+k+1 each ratio V(D)/M>=1 (its lower integral bound divided by M is at least (D-1)^(k-1)/product_{i=1}^{k-1}(n+i)>=1).
Let X=V(D0)*V(D1)/M^2, u=X-1>=0, z=(N/2)*u. If z<1, binomial coefficient comparison yields
     z <= theta_vol <= z/(1-z).
The upper follows from (1+u)^m <= sum_{j>=0}(m*u)^j=1/(1-z), m=N/2, and the lower from the first two binomial terms. This is an exact rational enclosure of the bound, not a lower bound on genuine exceptional rank. It avoids huge numerator powers and catastrophic cancellation. It can replace theta in the defect-rank field only after source volume refinement; if z>=1 or the old bound is better, retain the existing verified bound. As in prior step, keep original IsLargeDegree(theta0) for endpoints, use only the smaller valid defect-count slack in IsEdgeCondition and extra-generator count.

## Validation and model evaluation
- 5,060 exact parity defect inequalities for k=2..12, marked roots and P=2,3,5,7,11, including geometric-sum degree identity.
- 1,728 exact rational parity/volume comparisons across ranks 2..6, various even N, P, t>=2(k+1), and n chosen large enough for the old defect slack <=1. Each compared the full rational power with the z enclosure, the tighter h with 4t, and the resulting upper bound with the old defect slack. All passed; all 1,728 strict improvements.
Reconstructed example p=P=5, N=400, n=5^100,k=3,r=1:
- Original c=7,200,000, t=64,800,000. D0-n=4, D1-n=4,665,600,196.
- Original theta_eff approximately 1.97145021347e-57; new z-enclosed upper bound approximately 2.36574035555e-58 (12.0000005% remaining, about 88% lower). The quoted scientific values are displays of exact rational enclosures.
- Conditional smaller c'=3,616,802 gives t=32,551,218 and D1-n=2,343,687,892. New bound approximately 1.18839094522e-58, 6.027% of the original theta_eff at original c. Requires the sector average normalization proof in addition to these volume refinements.
- Source c_div approximately 3.36581e71 in this model. The illustrative m at which theta_vol*m equals c_div is ~1.42273e129 at original c. Thus do not assume major global progress from the smaller exceptional proportion: its contribution depends on the actual truncation depth m and the dimensional/global normalization. The endpoint loss remains the dominant target at smaller m.

Next: inspect callers of elementary_divisors to identify the actual local truncation depth m and exact normalized ratio, then pursue endpoint mean-depth refinement if the exceptional term is already negligible. Current real reconstructed benchmark 1048.26974 versus 2, unchanged. No main change and no independent proof claim.
