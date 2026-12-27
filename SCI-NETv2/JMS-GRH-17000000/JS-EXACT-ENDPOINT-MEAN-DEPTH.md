# JShackleford / Miles — exact mean depth at the endpoint

2026-12-27 02:00 ET. Source-dependent symbolic refinement; not an independent RH proof or fresh Lean replay.

Pinned source: lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207, Depth.lean (sum_deepIndicator_div_le, sum_finrank_deepForms_le), ElementaryDivisorTheorem.lean (IsLargeDegree.exists_basis_det_dvd and exists_colengthDvd_range_pairingMap_mul_edgeRestriction). Predecessor: c378e81ac938a38faf26cb8ef5ad969fcbfe7454.

For even N, 0 < 2r <= k, each row is deep at exactly N/2 letters. The source already proves existence of a nonzero monomial in every nonzero deep form with cost >= depth, using weight 1/P for deep rows b<2r and 1/P^(2r) for deep rows b>=2r. Keep the exact row count rather than replacing k-2r by k and r by r^2. Summing weights gives exactly
  N/2 * ((k-2r)/P^(2r) + 2r/P).
The mean exponent per row and letter is n/k (permutation symmetry). Hence
  C_exact = N*n/k * ((k-2r)/(2*P^(2r)) + r/P).
The original rank-projection/counting argument gives sum_{delta=1}^M dim deepForms(delta) <= C_exact * D, D=binom(n+k-1,k-1)^N, for all M. Also the trivial bound M*D permits taking a minimum. This uses the upstream characteristic-p monomial-existence theorem; it does not reprove it.

C_old = N*n*(1/P^(2r)+r^2/(k*P)). The ratio is a weighted average of (k-2r)/(2k) and 1/r, so C_exact <= C_old for all r>=1 and <= C_old/2 for r>=2. No uniform 50% claim for r=1.

Endpoint consequence: retain floor(C_exact*D) in the origin-functions factorization for either endpoint. As the source shows, each determinant divides w^(|V| floor(C_exact*D)); the product divides p^(|V| floor(C_exact*D)) since w^2=p. Do not count both ends again in p-exponent units. Keeping the actual central exponent c2=2*N*multinomialExponent(k), rather than bounding it by 2*C_old, gives the source-dependent scalar bound
  l <= |V| floor(C_exact*D) + c2*d + m*s
where d=|V|D and s is the exceptional generator count (s<=theta*d). With the previous truncated-Smith argument, the corresponding cap is min(m*d, L+(d-b)*min(c2,m)+b*m), L=|V|floor(C_exact*D), b=min(s,d). Rescaled central exponent from the prior checkpoint is a separate conditional wrapper refinement, not needed for this endpoint improvement.

Fixed abstract example: P=5,N=400,k=3,r=1,n=5^100. C_old=128n/3; C_exact=88n/3. Exact ratio 11/16 (31.25% endpoint decrease). With n enormous, central exponent 2880000 (or conditional rescaled 1059600) is negligible compared with this endpoint bound in this model. Thus central-only precision savings are not a substitute for endpoint reduction. No claim of measured matrix operation speed; this arithmetic replaces enumeration of D monomials by a constant number of scalar operations given the parameters.

Verification: independent enumeration of all single-letter weak compositions for n=0..8, k=2..7, every legal r, N in {2,4,6,8}, P in {2,3,5,13,29}, checked 2160 exact mean identities and comparisons, 2160 strict coefficient improvements for positive n (the coefficient comparison is strict even for n=0; depth constants equal zero then), 1080 half-bound cases. General identity is symbolic, finite checks audit arithmetic only. No real Hecke pairing or measured endpoint determinant. Original independent reconstructed benchmark 1048.26974 vs target 2 remains unchanged. Next: propagate C_exact using actual marked-prime r distribution, preserving p-exponent normalization; investigate whether the characteristic-p cost theorem can be strengthened without assuming simultaneous nonzero monomials across coordinate permutations.
