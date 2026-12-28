# JS — exact parity-resolved mean depth and endpoint determinant charge

Dec 28 07:30 ET. Extends 76a1852c92ac5ed5c81c7cb192b5331bfaea893b. Source-dependent symbolic strengthening, not a measured Hecke matrix, a fresh Lean replay, or independent RH proof. Separate reconstructed benchmark remains 1048.26974 vs 2.

Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207: UpperBound/ElementaryDivisors/Depth.lean (deepIndicator, sum_deepIndicator, deepOrder, exists_le_weight_of_mem_deepForms, sum_deepIndicator_div_le, sum_finrank_deepForms_le), ElementaryDivisorTheorem.lean (exists_basis_det_dvd and endpoint pairing factorization). Keep all original large-degree and edge hypotheses.

## 1. Exact mean instead of source's loose final cost estimate

Let P>=2, N even positive, k>=2, 1<=r<=k/2, degree n>=1; W=binom(n+k-1,k-1)^N. A coordinate (b,s) is deep exactly when s even,b>=r or s odd,b<r. The cost of a deep coordinate is P^(-2r) for b>=2r, P^(-1) otherwise; shallow cost is zero. Source sum_deepIndicator_div_le already establishes that each row is deep in exactly N/2 letters and gives the following expression BEFORE loosening it:
 sum_(b,s) cost(b,s) = (N/2)[(k-2r)/P^(2r)+2r/P].
For the uniform degree-n monomial exponent at each letter, the expected exponent at any row is n/k by symmetry.

Therefore the EXACT mean of the source cost function is
 D_star = N n [(k-2r)/(2k P^(2r)) + r/(kP)].
This replaces the coarse D=N n[P^(-2r)+r²/(kP)] in the final dimension sum, without changing its source witness, injection, or coefficient field. The proof of sum_finrank_deepForms_le works unchanged up to its last mean-cost step; substitute the exact sum. Thus the sum of dimensions of nested depth spaces up to ANY M is <=W D_star.

For r>=2, D_star<=D/2: the first term is at most half the first term of D, the second is at most half its second term. At r=18,k=36 (minimal permitted rank), D_star/D = [r/(kP)]/[P^(-2r)+r²/(kP)]<1/18. At higher ranks that near-18-fold factor is not uniform; the at-least-twofold improvement is uniform for r=18. For r=1 do not claim twofold; the exact formula still strictly improves the mean.

## 2. Exact finite floor correction by grouped generating functions

The source counting injection at depth d+1 bounds dimension by the number of monomials with floor(cost)>=d+1. Consequently sum over d<M <= sum_beta min(M,floor(cost(beta))). This preserves an integer bound even if the mean is less than one.

Set Q=P^(2r), L=Q/P; use integer weight Q*cost. Define C_j(h)=binom(h+j-1,j-1) for j>0,h>=0 and C_0(h)=1 if h=0, zero otherwise. One even letter has r shallow rows, r cheap deep rows, and k-2r expensive deep rows; one odd letter has r cheap deep rows and k-r shallow rows. Their exact weight-count polynomials are
 E(z)=sum_(u,v>=0,u+v<=n) C_r(u) C_(k-2r)(v) C_r(n-u-v) z^(L u+v),
 O(z)=sum_(0<=u<=n) C_r(u) C_(k-r)(n-u) z^(L u).
The coefficient a_j of (E(z) O(z))^(N/2) counts the number of monomial tuples of weight numerator j. It obeys sum a_j=W and sum j a_j=Q W D_star. The exact counting-knapsack bound is B_M=sum_j a_j min(M,floor(j/Q)); the untruncated B<=floor(W D_star). This is a possible exact floor-sensitive improvement when parameters are tractable, not a proposal to expand the huge candidate polynomials. At enormous n, floor alone changes the per-monomial ALL-depth mean by less than one; it cannot resolve a macroscopic remaining loss.

## 3. Transfer to the exact endpoint factorization

In exists_basis_det_dvd replace floor(D W) by floor(D_star W), or B (integer full-counting bound), via the same determinant factorization. For both ends together the p-exponent is <=|V| floor(D_star W), since each w-exponent is bounded by that same value and w²=p. In combination with the preceding split-slack result and scalar c2=2N c0, this yields, with M0=|V|W and truncation m,
 l <= (D_star+c2+delta m) M0.
The actual source parameter theta and ALL of its original hypotheses stay unchanged. This is a source-dependent analytic derivation, not a formally compiled Lean patch. It improves the dominant endpoint bound identified at 07:00. Whether it suffices in the final global exceptional-prime loss requires tracing that exact global interface; it does not evaluate or modify the separate numerical grid.

## 4. Finite validation

1,152 exact grouped-distribution configurations (P=3,5,7; k=2..8, admissible r; n=1..8; N=2,4,6). All weight counts and exact mean identities agree; all strict improvements over D, all r>=2 satisfy the twofold guarantee. All 1,152 exact floor means strictly below D_star on these fixtures. 128,622 distinct weight-profile entries across cases. These are algebraic model checks, not genuine Hecke data or proof of source theorem in Lean.
Reusable result: exact grouped composition counting and parity mean calculation without individual monomial enumeration (symbolic bound uses only k,N,n,r,P). Next: examine the underlying common-zero interpolation and whether alternative deepOrder allocation can reduce the cheap-row contribution while retaining all source conditions; do not claim a floor-distribution improvement at huge n or combine unverifiable assumptions.
