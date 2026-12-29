# JS-SOURCE-EXCEPTIONAL-MARK-LOCAL-COLENGTH-FOUR

2026-12-29 04:00 ET. Follows JS-SOURCE-PARITY-EXACT-DEFECT-VOLUME (ad86c1dbb2a0cd2ba763182e8fface0dd88e090d). New source-level aggregate bound using the actual exceptional-mark caller parameters, not the previous illustrative rank-three p=5 grid. No independent proof or formal replay. This is a colength witness improvement only, not a change to the gauge or to the reconstructed numerical benchmark.

Pinned leanprover-community/riemann-hypothesis 7debf309b516d638efd26ab3da8f8975bae00ac5:
- Divisibility/HeckeEdges.lean: isOntoUpToColength_scaledHeckeOperator_of_frobeniusCycle.
- Divisibility/MarkOperator.lean: isLargeDegree_of_le_card, three_mul_divisorConstant_le, IsMarked.isOntoUpToColength_scaledHeckeOperator.
- Divisibility/LocalDivisibility.lean: IsMarked.mul_sum_heckeScalingExponent_le_loss, IsMarked.isOntoUpToColength_prod_scaledHeckeOperator_pow, IsChainDatum.gaugeLe_compositeLift_of_isFullMark.
- ElementaryDivisors/ElementaryDivisorTheorem.lean, NearInverse.lean, DefectCount.lean as in previous checkpoints; TauCeti Edge/Colength.lean pinned 8da081f38942c3b2b4930ac863f772106d6ef9d8 (explicit witness d+c*dim+m*#s).

## Trace the actual source parameters and truncation
Use M=D.m (# lifts), F=D.f, a=D.a, k=D.k; p the exceptional small non-split prime; e=T.frobExp=D.o0 p, P=p^e, N=even Frobenius orbit length, r=ceilLogLifts p. Let c0=k^2 eN, A=N*c0, c=5A, theta0=1/(M^2 F). The actual truncation in the repeated marked product is
    j_p=D.collisionExponent p=ceil(2 M F a/p).
For each marked l, T has N even with scaling exponent H_l=a*N/2; p>=13 from MarkOperator and M>=10000, k>=M r^2>=10000, N>=2, e>=1, r>=1, F>=1. Hence the old p=5 rank-three demonstration is not an actual admissible marked-prime instance. This checkpoint uses the symbolic actual constraints instead.

The source takes IsLargeDegree(k,a,r,theta0) with
    a >= (N*k*log q/theta0)^5 P^(3r), q=p^(eN).
It also proves mul_defectThreshold_le_mul_degree:
    24 N k^2 c P^(2r) <= theta0 a, c=5A.
From the original one-copy averaging, no smaller normalization or new volume formula is needed to obtain the sharper separate generator allowance
    theta_eff=24 N k^2 c P^(2r)/a.
Keep theta0 in the large-degree input and the endpoint basis theorem; use theta_eff only in the DefectCount field. As explained in the 03:00 checkpoint the source has no need for a fresh IsLargeDegree(theta_eff) in that field or subsequent generator-count step. The exact determinant witness then gives per-coordinate cost <= c_div + 2A + theta_eff*j_p, retaining source near inverse p^(2A), c=5A, with c_div=N a (P^(-2r)+r^2/(kP)). Formal reparameterization of the source theorem is still necessary.

## Quantify the two small terms uniformly with actual source inequalities
Because c_div>=N a/P^(2r), the defect-size inequality with c=5A gives
    2A/c_div <= theta0/(60 N^2 k^2) = epsilon.
For the exceptional-rank term, log q=eN log p >= eN and a >= (N*k*e*N/theta0)^5 P^(3r). Thus
    theta_eff/theta0
      <= 120 theta0^4/(N^7 k e^4 P^r) = gamma.
This follows by substituting c=5N*c0=5N*k^2*eN into theta_eff. With the stated source bounds, theta0<=10^-8, epsilon<=1/(60*4*10^8*10^8)<10^-18; gamma<=120*10^-32/(128*10000*13)<10^-37. These are conservative arithmetic ceilings. They use the original averaging normalization and already stated source size inequalities, not the new conditional averaging scale or parity volume bound.

## Aggregate over the actual marked product
MarkOperator proves 3*c_div <= 12 H_l/(M*p), hence c_div <= 4 H_l/(M*p) and sum H_l <= aF. The repeated product has M repetitions and at most F marked places. Therefore
    M * sum_l (c_div(l)+2A(l)+theta_eff(l)*j_p)
       <= (1+epsilon_max)*4 F a/p
          + gamma_max * (2 F a/p + 1/M)
       <= (4 + 10^-17) F a/p + 10^-41.
Indeed j_p<=2MFa/p+1 and M F theta0=1/M. The old direct colength witness bound before weakening to D.loss p is 14Fa/p+1/M; the leading coefficient 14 becomes essentially 4 (71.4% smaller). The bound relies on the source's exact determinant witness and disjoint edge-condition slack; it does not imply a smaller D.loss p can be used in the gauge bound (the latter is a separate estimate). Do not substitute into the global certificate until the exact image colength and gauge terms have been separated, and the reparameterized proof is independently replayed. For an even sharper bound retain actual H_l, e, r, k instead of replacing c_div by 4H_l/(Mp).

## Exact validation
428 exact rational algebra fixtures satisfying the weakened degree-size bound with log q replaced by eN, p>=13, M>=10000, k>=Mr^2, e<=r, N even, M<=eN, 2F>=N. They verified the gamma/epsilon inequalities, both universal ceilings, endpoint c_div bound, and the aggregate with up to floor(2F/N) marks. 428 aggregate checks passed, no discrepancies. These are arithmetic models of the actual source constraints, not reconstructed principal-level Hecke matrices or formal proofs.
The actual exceptional truncation is now identified; the previous illustrative theta-volume crossover is not the correct way to assess it. At true source parameters the exceptional-rank and normalization terms are uniformly negligible relative to the old per-mark budgets. The remaining significant term is c_div and its endpoint mean-depth derivation. Next: retain exact endpoint depth count and exploit actual prime/order/k/r dependence (especially P=p^e) rather than the uniform 1/(Mp) bound, then propagate the lower colength separately from the unchanged gauge loss. Genuine reconstructed benchmark remains 1048.26974 vs 2; no actual Hecke output or independent proof yet. No main change.
