# JS — exact marked-place degree and level-index contraction

Status: source-dependent symbolic reduction, not fresh Lean replay, actual exceptional-prime Hecke matrix, or independent RH proof. Separate reconstructed benchmark remains 1048.26974 vs target 2. Previous split endgame d8298200b2aa0a14751cc38bc8339838889eb5ae and index cap dc25f8357e90e34dd0ba98b9da246a0862934733.

Pinned source lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207:
- UpperBound/Objects/Weights.lean, columnCount
- UpperBound/Size/ShortColumns.lean, sum_height_mul_columnCount_le and span_isShort_eq_top
- UpperBound/Divisibility/ColengthAtLevel.lean, sumDegreeOf_eq, mul_sumDegreeOf_le, exists_colengthDvd_upIntegralForms_pow
- UpperBound/Divisibility/LocalDivisibility.lean, level-N branch
- Lib/GLn/SchurModule/SchurMatrix.lean, sum_tableauWeight
- Reduction/PrimeSums.lean, f_eq_card_aPlaces_mul.

Let A=#aPlaces, T=dim SourceForm, B=log b, L=log x1. In the source rank k>1, columnCount at heights h<k is exactly a at h=1 on A places and zero elsewhere. In particular the source degree at each place is exactly a or zero, not merely <=a. (For k=1 the degree would vanish; the source positive-rank regime is k>1.) The source identity sum_tableauWeight gives total degree Aa of each basis vector. Source sumDegreeOf_eq proves equal contributions for all k variables by determinant conjugacy. Keep the identity instead of the final inequality:
  k * sumDegreeOf(u) = T * A * a.
The free level class count is already identified with the source dimension in mul_sumDegreeOf_le. This is a dimension-weighted degree identity, not a claim about individual weight vectors. Since the source witness in exists_colengthDvd_upIntegralForms_pow uses exactly l*(varrho+2) where l=sumDegreeOf(inr ()), and (varrho+2)*a <= m*b*k, its chosen exponent e obeys
  e <= m*A*b*T
instead of m*f*b*T. Use the same submodule, not a different Hecke operator. The level-N gauge bound stays unchanged (the source uses gain=0 and gaugeLe_compositeLift_at_N).

The source explicitly identifies f=A*phi(q0), with phi(18480)=3840 in the current candidate. Thus the per-dimension N colength budget contracts by 3840 from mfb to mfb/3840. This also shows why the actual marked place count can be retained without enumerating global classes or the Weyl basis.

Keep exceptional support as in dc25f8357e90e34dd0ba98b9da246a0862934733. The prior cap was
  E_I <= fa*14(L+3)+3*x1/m+mfb*log N.
Using m^2<=4x, B^100<=x, log N<=24mB+sqrt B and a=xb, the new bound is
  E_I/(fa) <= 14(L+3)+3*x1/(mfa)+(96B+2/B^(99/2))/3840.
Since x1<=b, m,f>=1 and L^6<=B, for B>=10^6 put t=B^(1/6)>=10. The first terms other than 96B/3840 are at most 14t+46 <= t^6/1000: indeed t^6>=10^5*t, so t^6/1000>=100t>=14t+46. Hence
  E_I <= (0.025+0.001)faB = 0.026faB.
This is a 6038x tightening of the previous loose 157faB cap in this particular scope, not a 6038x reduction of total loss or the reconstructed benchmark. Retain gauge cap E_G<=240faB. In the same split endgame, replace 1570z/(1-rho) with 0.26z/(1-rho) in the numerator of the coefficient of 1/B, with z=log(1+2b²)/B, rho=f/(N-1). The leading archimedean 2faB³ remains in that route. The short-form source basis also uses degree Aa, hence it can take exponent 6(kf+Aa) rather than 6(kf+fa) in the generic short-basis bound C=6(q1*d)(fk)^2; the ramifying operator multiplies by 4^f. This is an exact interface already compatible with earlier sparse-place work; do not count a second improvement without comparing its source dependencies.

Validation: 2275 exact symmetric-power/tensor total-degree equalities on small model ranks 2..8, degrees 0..12 and 1..5 marked places (203476 composition enumerations); 4991 exact scale inequality comparisons t=10..5000; Euler totient counted directly via gcd=1 over 18480 residues, 3840. Zero mismatches. The source theorem and symmetry derivation establish the symbolic step; the model fixtures are not actual Hecke data. The formula avoids explicit basis enumeration, whose one-place size is binom(a+k-1,k-1), and replaces that part with a scalar product/division. No genuine-data timing claimed. Reusable for weighted-degree/colength trace computations with known support and conjugacy.

Next: the level index budget is now subleading; do not further tune it. Compare exact short-basis and composite lift row/slack terms with the earlier conditional sparse-place route before combining, and prioritize the genuine weighted pairing. The present work leaves source dependence, formal replay and the actual exceptional operator open.
