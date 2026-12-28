# JS — cyclic contraction monic basis and exact doubled Smith lower profile

Dec 27 22:30 ET. Source-interface result conditional on admissible source level and marked orbit. Extends 6a9cb848b2a468f19f579062f59f0a47775faba7. No full global weighted determinant, fresh Lean replay or independent RH proof. Separate benchmark remains 1048.26974 vs 2.

Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207: UpperBound/ElementaryDivisors/TwistingData.lean letterMatrix, frobenius_pow_congr, deepIndicator; ElementaryDivisorTheorem.lean edgeHeckeOperator; Depth.lean divisorConstant and sum_finrank_deepForms_le. Use T even, p=535919, source rank k>=2.

## 1. All cyclic adjacent contractions simultaneously

The previous checkpoint used only the h=T/2 disjoint pairs, B_s=sum_i X_(i,s)^p X_(i,s+1) for even s. Include ALL T contractions, with cyclic s+1 including wrap. The previous residue Frobenius contraction invariance holds for both parities, so D_p L(g) B_s is divisible by p for every edge and every s.

For each s choose index i_s=1 for even s, 2 for odd s. Give X_(i_s,s) weight 2 and every other variable at letter s weight 1; break equal weighted degree by any monomial order. The unique highest-weight term of B_s is
  M_s = X_(i_s,s)^p X_(i_s,s+1).
Its weight is 2p+1, strictly greater than p+2 or p+1 since p>1. The M_s have pairwise disjoint supports: at a shared letter the incoming index i_(s-1) differs from outgoing i_s, also at wrap because T is even. All leading coefficients equal 1.

For every monomial M, there is a unique factorization M=(product M_s^j_s)*R with R not divisible by any M_s: explicitly j_s=min(floor(e_(i_s,s)/p), e_(i_s,s+1)). Replace M by (product B_s^j_s)*R. This new polynomial has leading monomial exactly M, coefficient 1, and all other monomials smaller in the SAME multidegree. For any fixed multidegree the transition is unitriangular, hence a basis over the unramified DVR and over its residue field, not merely an independent set. No case of a cyclic leading-term overlap occurs. This yields explicit independent contraction factors in a canonical monic basis without a Gröbner solver or any choice of complement.

All transposed edge sums applied to this basis element are divisible by p^(sum_s j_s). Thus the span of any subset of these basis elements is primitive. The Smith preimage argument from the preceding checkpoint forces at least as many elementary divisors of valuation >=d as the number of basis elements with sum j_s>=d (times number of source classes). This is a conditional lower profile for the source-shaped operator; no actual source matrices are reconstructed.

## 2. Exact doubled mean and comparison with published source upper envelope

Let C(a)=binom(a+k-1,k-1), C(n)=0 for n<0. By symmetry the mean of j_s across the degree-a weight basis is exactly
  E[j_s] = sum_(l>=1) C(a-p*l) C(a-l) / C(a)^2,
because each of those inequalities concerns one coordinate at each of two independent letters. Linearity of expectation works even though adjacent j_s are dependent. Therefore at truncation J>=T floor(a/p) the mean truncated Smith valuation has lower bound
  L_cycle = T sum_(l>=1) C(a-p*l) C(a-l)/C(a)^2.
This EXACTLY doubles the disjoint-pair diagnostic (T/2 multiplier), while allowing shifts distributed at every letter. Previous scalar bounds give
  T max(0,(a+1)/((p+1)k)-1) <= L_cycle <= T(a+k-1)/((p+1)(k-1)).
These bounds describe the guaranteed lower diagnostic ONLY, not the full loss. Compare the source deepForms upper divisorConstant = T*a*(p^(-2r)+r²/(kp)). In the large-a scale the ratio of leading cyclic lower expression to that upper envelope is approximately
  1/[(p+1)(k/p^(2r)+r²/p)],
which depends on actual rank k and index r. In particular do not infer near-saturation; the source p^(-2r) term may dominate. The source's later primitive and defect terms still require separate care, and our diagnostic concerns the complete edge sum, not an asserted sharp deepForms bound. It gives a concrete floor below which a future proposed upper global Smith certificate cannot go.

## 3. Exact profile by a small-state cyclic transfer

For letter s let u_s be the incoming-index exponent and v_s outgoing-index exponent; they are distinct variables of total degree a. Remaining coordinates have C_(k-2)(a-u_s-v_s) compositions, with zero-variable convention 1 at degree zero, 0 otherwise. Put state i_s=floor(v_s/p) in {0,...,floor(a/p)}. Build a polynomial transfer
  K_(i,j)(z) = sum_(v: floor(v/p)=j) sum_(u=0..a-v) C_(k-2)(a-u-v) z^min(i,u).
Then the entire multiplicity polynomial of the universal shifts is trace(K(z)^T), since the cyclic transitions charge min(i_s,u_(s+1)), exactly j_s. No independence assumption across adjacent contractions. Coefficient sums are total dimension C(a)^T, and first derivative at 1 equals total dimension times L_cycle. The transfer can be truncated for a chosen precision without materializing the T-letter basis, though a itself is still enormous and no actual runtime comparison is measured.

Validation: 105,600 exact disjoint-leading-support and strict-weight checks; 540 exact finite transfer identities, including direct enumeration where small enough, all consistent. For k=3,p=3,a=4,T=4, coefficients [27106,20156,3246,116,1], mean 0.5333333 (double the disjoint-pair value); this is a model only. The unitriangular leading monomial argument proves the structural statements. Reuse: monic multigraded contraction bases, exact truncated valuation-profile counting, and depth-relative separator shifts.

Next: remove these explicit universal factors from the residual pairing problem and seek an upper bound for the factor-free standard monomials. The known lower profile alone does not close the exceptional-prime upper loss target or independently establish RH.
