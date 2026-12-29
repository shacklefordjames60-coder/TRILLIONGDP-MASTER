# JS-SOURCE-EXACT-ENDPOINT-PARITY-COST

2026-12-29 04:30 ET. Follows JS-SOURCE-EXCEPTIONAL-MARK-LOCAL-COLENGTH-FOUR (b49a57c4ec055c0d1ebf58767a5b4c9020ff72e8). Exact counting refinement of the source endpoint mean depth; actual exceptional-prime source constraints, not a real Hecke matrix or compiled independent proof.

Pinned leanprover-community/riemann-hypothesis 7debf309b516d638efd26ab3da8f8975bae00ac5:
- src/New/UpperBound/ElementaryDivisors/Depth.lean: sum_deepIndicator_div_le, sum_finrank_deepForms_le, divisorConstant.
- ElementaryDivisorTheorem.lean and Divisibility/MarkOperator.lean, LocalDivisibility.lean as in prior checkpoint; src/New/Reduction/Data/AdmissibleData.lean: m_mem, r_mem, k=r_target+1-m, x=exp logX. The actual source has p>=13, r=ceilLogLifts p, P=p^e, N even, M=D.m>=10000, M<=2 sqrt(x), target rank R>=x^5, k=R+1-M. Avoid conflating R with block rank r.

## Retain the exact parity sum already present in Depth.lean
The source assigns each deep variable (b,s) cost P^(-2r) for b>=2r and P^-1 otherwise. Each row b is deep exactly N/2 times (one parity). For 2r<=k, the source's own first equality in sum_deepIndicator_div_le therefore gives the exact cost sum
    (N/2)*[(k-2r)/P^(2r)+2r/P].
The existing sum_finrank_deepForms_le first bounds each depth-space dimension by the number of monomials with floor(cost)>=depth, then uses the exact mean exponent n/k for each variable. Do not perform the final weakening from r to r^2 or from N/2 to N. This yields the endpoint constant
    c_div* = N n [(1/2-r/k)/P^(2r)+r/(kP)],
instead of c_div=N n [1/P^(2r)+r^2/(kP)].
No change is proposed to the underlying cost theorem, lattice or rank bound; parameterize the endpoint determinant proof by the refined mean from the same sum. Both endpoint determinants then divide the respective w powers with the new mean budget. Their product together costs c_div* per coordinate in p-powers, via the exact TauCeti Edge/Colength witness. This source-level improvement still requires formal proof replay through exists_basis_det_dvd.

## Actual source-mark scaling
For a marked place H_l=a*N/2 and sum H_l<=aF, the repeated endpoint total is bounded by
    2 M F a [(1/2-r/k)/P^(2r)+r/(kP)].
Normalize by Fa/p. The new coefficient is
    L_p=M p (1-2r/k)/P^(2r) + 2 M r p/(kP)
      <= M p/P^(2r) + 2 M r/k.
The actual source rank relation makes the second term tiny, much stronger than k>=Mr^2. Since M>=10000 and M<=2 sqrt(x), x>=25,000,000. With R>=x^5 and k=R+1-M, k>=x^5/2. Also r<=M (p>=2), so
    2Mr/k <= 2M^2/k <=16/x^4 <=4.096e-29 <5e-29.
For the first term, p^r>=M, r>=1, e>=1, hence Mp/P^(2r)<=1. More precisely:
- p<M: r>=2; from p^r>=M, p^(2r-2)>=M. Then Mp/P^(2r)<=p^(1-r)<=1/sqrt(M)<=0.01.
- p>=M: r=1; first term <=M/p (and actually M/p^(2e-1)).
- e>=3 (source exceptional e=o0 is odd): the first term has the further multiplicative suppression p^(-2(e-1)r) relative to e=1, at most p^-4. The second acquires p^(1-e).

Retain the original near inverse and the prior 04:00 uniform bounds for normalization and defect-rank slacks against the coarse c_div (do not assume A<=c_div*). Their aggregate contribution <=(4*10^-18+2*10^-37)*Fa/p+10^-41. Adding the refined endpoint gives a proposed local colength upper witness
    [(min bound below)+10^-17] * Fa/p + 10^-41
per coordinate, where the min bound is 1 globally, 0.01 if p<M, and M/p if p>=M; the exact L_p and actual e are available for sharper calculations. Compared with the 14Fa/p+1/M old local witness, the uniform leading constant is essentially 1 (92.86% smaller), and for the small-prime region it is at most 0.01 (99.9286% smaller). This is a source-dependent colength-only conclusion, not a new D.loss gauge, not a measured actual Hecke result, and not a certified global improvement.

## Exact checks
- Enumerated 334,272 degree-composition fixtures across k=2..8, n=0..8, r<=k/2 and P=2,3,5,7. Recovered the parity-weighted mean by direct summation; 1,728 exact mean/budget comparisons over even N=2,4,8, including 1,536 strict improvements over coarse budget. No discrepancies.
- 254 exact source-scale arithmetic fixtures using x=s^2>=25 million, M between sqrt(x) and twice that, actual k=R+1-M with R=x^5 or 3x^5, ceil log r and e odd <=r. 186 p<M, 68 p>=M, 58 e>=3. Verified rank and prime-split bounds, exact endpoint coefficient, and uniform ceiling. These are finite arithmetic fixtures within the cited inequalities, not computed conjugate places or genuine matrices.

Next: use the actual p-dependent coefficient in the global weighted colength sum. Rather than uniform replacement, split p<M (factor <=M^-1/2), and p>=M (factor <=M/p); exploit source prime-sum estimates to sum M log(p)/p^2 and separate this witness from the unchanged gauge loss. Evaluate what actually reaches the global error unit; keep benchmark 1048.26974 vs 2 unchanged until a genuine certificate or appropriate replay is produced. No main change.
