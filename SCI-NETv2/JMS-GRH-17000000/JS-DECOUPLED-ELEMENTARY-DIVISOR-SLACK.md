# JS — decoupled elementary-divisor slack and exact endpoint loss

Dec 28 07:00 ET. Builds on 6013d64fcc76420d240d71e603aa2bbaa767f435 (parity-resolved volume). Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207, ElementaryDivisorTheorem.lean (IsLargeDegree, exists_isEdgeCondition, IsEdgeCondition.exists_finset_smul_top_le_range_sup_span, exists_colengthDvd_range_pairingMap_mul_edgeRestriction, elementary_divisors, elementary_divisors_length). Symbolic source-dependent strengthening; not a formal replay, fabricated pairing, or independent proof. Separate reconstructed benchmark remains 1048.26974 vs 2.

## 1. The original large-degree parameter and the actual residue-space slack can be decoupled

Keep EVERY stated IsLargeDegree hypothesis with 0<theta<=1; do not substitute a smaller theta into its degree requirement. Specialize P=p odd, N even, q=p^N, k>=2, 1<=r<=k/2. Write c0=k²N, c=5k²N², t=3kc=15k³N². Keep the same C,S,Av,b,b' and congruence witnesses. The preceding parity-volume proof gives I dim(S)<=(1+delta)W with delta=A/(1-A), A=N(k-1)[2(k+1)+4t(p^(2r)-1)]/(2n). Here W is the weight-space dimension, I the parahoric index.

Source inspection: IsEdgeCondition's only use of theta is its index_mul_finrank_le field. The proof of exists_isEdgeCondition constructs C,S,Av independently of theta once large-degree conditions are met. Reconstruct the same certificate with parameter delta using the sharpened volume field, while retaining h_large at original theta. The generator lemma requires only that certificate and k>=2, not a new large-degree condition at delta. It yields an integer count #s<=delta M for M=|V|W. The old code used #s<=theta M. This explains why the smaller delta is allowable despite the unchanged n lower bound.

## 2. Quantitative gap using actual large-degree assumption

The source degree condition implies
 n >= (N² k log(p)/theta)^5 p^(3r) >= N^10 k^5 p^(3r)/theta^5,
 since p>=3 and log(p)>1.
From the parity bound A<=2N(k-1)t p^(2r)/n,
 A <= 30 theta^5/(k N^7 p^r).
For k>=2,N>=2,p>=3,r>=1 this is <=1/2, so
 delta <= 2A <= 60 theta^5/(k N^7 p^r).
Thus delta/theta <= 60 theta^4/(k N^7 p^r). In the candidate N=2^7216*3^13>2^7236, this is strictly less than 2^(-50646), uniformly in permitted theta. No actual finite residue rank has been measured; this is a bound implied by the source's assumed inequalities.

## 3. Carry the improved slack through the real pairing factorization

Let D=divisorConstant=N n (p^(-2r)+r²/(kp)), c2=2 N c0. The actual witness exponent before the final simplification is
 l=|V| floor(D W)+c2 M+m #s.
The determinant endpoints have combined p-exponent <=|V|floor(D W); scalar near-inverse contributes c2 M. Neither depends on the smaller delta. With the refined generator count, the SAME factorization yields
 l <= (D+c2+delta m) M,
 rather than (3D+theta m)M. The mapping along f in elementary_divisors has no theta-dependent extra losses, and the length corollary multiplies by length(O/p). This is a source-level replacement for that theorem's numeric upper bound under the SAME original degree hypotheses, conditional on the analytic volume lemma, not a new Lean-certified theorem.

Moreover c2/D <= 2k²N p^(2r)/n <= 2 theta^5/(k³ N^9 p^r), which uses the source degree inequality, not an assumption about measured ranks. For the candidate N>2^7236, c2/D < 2^(-65123). Consequently the retained D term (from endpoint determinants) dominates the fixed part. The m-dependent fraction drops massively compared with the loose theta m. No assertion that D or the total global loss can now fall below the target 2; this estimate is not the reconstructed rank-three grid and cannot be inserted into it without checking its interface.

## 4. Exact finite validation and next mode

18,000 exact rational comparisons of the split slack, scalar/fixed endpoint term and three truncation values, across p=3,5,7,13; N=2,4,6,8,16; k=2..10; admissible r; theta=1,1/2,1/5,1/10; n equal to 1,3,10 times (N² k/theta)^5 p^(3r). All strict versus the looser endpoint formula. These are algebraic fixtures using log(p)>=1; not all satisfy the full source q>=n^4 requirement and none validates an actual Hecke matrix. General inequalities above establish the conditional symbolic estimate. No matrix allocation; constant many symbolic powers and rational operations for the bound.

Next: trace D itself (its mean-depth estimate) and its actual transfer through the final global exceptional-prime inequality. The slack and scalar terms are now negligible under true source degree assumptions; repeatedly tightening them cannot eliminate the dominant endpoint bound. Do not re-run the grid or claim closure of the genuine source pairing. Reusable technique: decouple parameter used for existence hypotheses from independent quantitative output certificate and preserve exact endpoint determinant charges.
