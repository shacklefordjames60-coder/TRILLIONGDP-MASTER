# JS — primitive edge-condition interface and sector adjointness

Status: source audit and mathematical proof-interface weakening, exact fixture arithmetic, no modified Lean build, no genuine principal-level weighted Hecke matrix or independent RH proof. Separate reconstructed benchmark 1048.26974 versus 2 unchanged.

Pinned source lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207. InvariantAverage.lean (dualOperator_conjSubst, dualOperator_mulVec_single_mem_smul, dualOperator_mulVec_mem_smul, largeWeightTrace_mem); ElementaryDivisorTheorem.lean (IsLargeDegree, exists_isEdgeCondition, IsLargeDegree.exists_basis_det_dvd, IsEdgeCondition.exists_finset_smul_top_le_range_sup_span, exists_colengthDvd_range_pairingMap_mul_edgeRestriction). Continues 504d3a1b76dc9f9a14a48628d24c140d8c7a583e and bfb0faa91997d5e0a0f9b8ff1868c17c833a98a3.

## 1. Minimal restricted adjointness lemma (instead of rebuilding the Schur operators)

For block-supported alpha of block degrees d_i <= total D, use eta_alpha=p^Cavg * product(alpha_v!)/product_i(d_i!), and set eta=0 for off-block monomials or total degree>D. Then eta is integral for Cavg given the joint carry upper bound. For a Levi element a its substitution matrix A=(a^-1)^T tensor a preserves each ordered block-pair of variables. Both A and A^T preserve total degree, each block-pair degree, and block support. Terms in the unsupported sectors have zero eta on both sides; different multidegrees have zero coefficients. Within a supported multidegree, eta_alpha/alpha! is constant. Thus Fock factorial adjointness gives exactly
  coeff_gamma(linSubst A monomial alpha) eta_gamma
    = eta_alpha coeff_alpha(linSubst A^T monomial gamma).
No adjointness for arbitrary variable mixing is needed.

The actual source dualOperator_conjSubst calls h_adj A gamma alpha only for this Levi conjugation substitution A. Replace the stronger IsAdjointWeight argument by the restricted predicate to obtain the same proof. The later source dualOperator_mulVec_single_mem_smul has no adjointness hypothesis; dualOperator_mulVec_mem_smul uses adjointness only to move the polynomial conjugation past a Levi translate via dualOperator_conjSubst. Thus the source all-conjugate ideal control holds on the full tensor space for the new weights. No new density lemma needed.

For a fixed block pattern sigma, the coordinate projection pi_sigma commutes with every Schur operator, since its entries vanish if a tensor-slot block changes. It maps each generator of largeWeightSubmodule either to itself or zero, hence preserves that submodule and its J multiple. Consequently the whole-space ideal control projects to the chosen sector; the trace on its finite free large-weight submodule lies in J. The corresponding ordinary full trace is p^Cavg times identity evaluation on that multidegree, by the single-pattern count. The trace difference for a high-row-weight monomial vanishes since its image lies in the high-weight submodule (same source proof with projected domain/codomain). The sum over multidegrees gives the desired smaller IsAverage witness mathematically. To machine-replay, define restricted adjointness, generalize three source lemmas that propagate it, and define projected traces. No division by a nonunit in the ideal congruence is required.

Exact coefficient replay over five unimodular block-diagonal conjugations, all 5-variable exponent pairs of equal total degree 0..5: 111,260 comparisons (19,680 nonzero), zero discrepancies. This confirms the key algebraic identity in finite cases, not a compiled Lean theorem.

## 2. A separate, substantially weaker primitive edge-size interface

The source's IsLargeDegree is a convenient sufficient bundle of hypotheses, not necessarily a minimal assumption. Audit its actual uses:

- exists_isEdgeCondition uses block nonempty/rank 2r<=k, positive c, n>=1, theta<=1, and derives two explicit antecedents: N*k*(ell+2)*n+n+k<P^ell (ell+ell=N) for averaging; and 8*N*k*(3*k*c)*P^(2r)<=theta*n with 2(k+1)<=3*k*c for dimension counting.
- exists_basis_det_dvd at both endpoints uses h_large only at sum_finrank_deepForms_le to supply block_pos and two_mul_block_le; no theta-dependent asymptotic needed.
- exists_finset_smul_top_le_range_sup_span uses the hard-coded c only to prove the precision relation 2*C+1<=c-1 (p^C w divides w^(c-1)) and to lower the congruence modulus. Its generator lemma already accepts arbitrary scalar and modulus.
- the final colength bound uses h_large additionally to replace C by 2*divisorConstant. Keep the actual C instead (as done in 02:00 checkpoint), avoiding that coarse assumption.

Therefore for the local proof, under the remaining original coefficient-field/bijection/edge-factorization requirements, a sufficient replacement set of numerical primitives is
  N=2ell, 0<2r<=k, n>=1, 0<theta<=1, c>0,
  N*k*(ell+2)*n+n+k<P^ell,
  2(k+1)<=3*k*c,
  8*N*k*(3*k*c)*P^(2r)<=theta*n,
  2*C+1<=c-1.
Keep ordinary source construction with C=2*N*multinomialExponent(k), or conditionally use C=N*(Cpair+Cavg) after the sector/scalar-generalized wrappers. The cited proofs accept c as a freely chosen natural in the underlying averaging and defect lemmas. The local colength cap remains endpoint loss + C*dimension + theta*m*dimension. This weakening removes the need to impose independently n^4<=q and (N*k*log q/theta)^5*P^(3r)<=n at this LOCAL theorem interface; those stronger conditions may still be used in upstream global number-field/prime selection and are not removed from the global proof.

## 3. Quantitative screen for the fixed abstract rank-three inputs

P=p=5,N=400,k=3,r=1,ell=200,n=5^100. Exact size, rank, c-threshold and scalar-precision checks pass. The source's bundled size condition imposes theta >= N*k*log(q)*P^(3r/5)/n^(1/5) approximately 2.12763625e-8. Using 1.6<log 5<2, exact integer arithmetic proves theta=1e-8 fails that sufficient bundle and theta=3e-8 passes.
- Original c=7200000,C=2880000: primitive dimension allowance theta=(15552000000000)/n approximately 1.97145021e-57.
- Original scalar with minimally sufficient c=5760002: theta=12441604320000/n approximately 1.57716072e-57.
- Conditional sector scalar C=448000, c=896002: theta=1935364320000/n approximately 2.45336574e-58.

The prior tiny theta was a primitive dimension condition, NOT automatically a legal IsLargeDegree instance. The new explicit interface identifies how that gap can be closed locally without making a false application of the original theorem. The direct local allowance is about 49 decimal orders below the bundled lower threshold, not a 49-order improvement to the reconstructed benchmark or a claim of global GRH. Real savings depend on m and on global constraints beyond this theorem; the unweighted endpoint loss remains dominant in the rank-three fixture.

Next: use the primitive interface to determine which upstream global inequalities actually require the original stronger hypotheses. If they are essential, report that exact blocker; no more denominator-only tuning. Relevant reusable result: avoiding sufficient-condition inflation in modular linear-algebra and trace certificates; requires formal integration and testing on actual numerical inputs before practical runtime claims.
