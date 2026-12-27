# JS — retain uninflated archimedean and determinant budgets in split endgame

Status: source-dependent symbolic endgame recombination, not fresh Lean replay, actual weighted Hecke pairing, or independent RH proof. Separate reconstructed benchmark 1048.26974 versus 2 unchanged. This is a standalone improvement to the split-index route of dc25f8357e90e34dd0ba98b9da246a0862934733, not asserted stronger than other previously studied conditional modes.

Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207; fetched Reduction/ShortAndEnough.lean (span_short_integralRamified_eq_top), Determinant/Twist/LongForms.lean (exists_hasSmallRatios_heightLe_liftDeterminant_div, heightLe_chainDeterminant_one_div, integral_forms_long), OneLift/LiftVolumeHeight.lean (heightLe_liftDeterminant_ratio), Reduction/Data/Sizes.lean (r_le_two_mul_k, m_sq_mem_Icc), Reduction/Data/AdmissibleData.lean (k definition and rank ranges). Use the previous explicit index error cap E_I<=157faB where B=log b; keep gauge error unchanged.

## 1. Upper short-form cost, before inflation

The last proof in span_short_integralRamified_eq_top uses the exact combination x^99+4*errorUnit+2*b before bounding it by faB^4. Keep U=x^99+4faB³+2b. This needs no improved norm estimate, no altered twist or gauge assumption.

## 2. Lower long-form cost, before inflation

In LiftVolumeHeight.heightLe_liftDeterminant_ratio the actual height bound before the magnitude inflation is, per target dimension and lift,
  3A + r*denBudget + 10m*x1 + k*(6*denBudget-directionAmount),
  A=f*m*b*B², denBudget=faB³/(m*k).
The proof explicitly replaces this by k*(B*denBudget-directionAmount) only at the final h_bound. Retain the earlier bound for every lift with the same regular family, same comparison operator, same denominator and L-value estimates. Summing over m and adding the source's scalar b cost for the chain determinant gives
  height(Z(1)/Z(theta_i)) <= d*[b + 3 f m² b B² + (6+r/k)faB³ +10m²x1 - mainAmount].
The remaining argument in LongForms.integral_forms_long has auxiliary completion cost <=d*b, then inflates both b costs to faB⁴. Retain the original b. Hence
  d*(mainAmount - V) <= c+2 delta,
  V=3 f m² b B²+(6+r/k)faB³+10m²x1+2b.
This uses existing source regular-family, determinant, auxiliary-form and height machinery. No new geometric or analytic theorem inferred from test counts.

## 3. Endgame recombination with sparse index

Let rho=f/(N-1)<=1/2, Lb=log(1+2b²), fill=1-4/b². The split gauge/index checkpoint established delta <=d*5*Lb*E_I/(1-rho). Use the same family with n>=fill*d and n<=d, so c<=n*(mainAmount-m*totalRemainder+U). Cancel mainAmount with d*mainAmount using its nonnegativity; U>=0. Obtain
 m*totalRemainder <=
  [(10+r/k)faB³ +3 f m² b B²+x^99+10m²x1+4b
    +10 Lb E_I/(1-rho)]/fill.

The actual rank condition hundred_mul_m_le_k and r+1=k+m give r/k<=1.01. Actual source m²<=4x and a=xb give 3f m² b B²<=12faB². Source scale x^(10^6)<=x1, x1^(10^6)<=b implies x^99<=b for x>=1; the source chain-scalar estimate m²(t*x1)<=b with t>=1 gives 10m²x1<=10b. Thus x^99+10m²x1+4b<=15b. Insert E_I<=157faB:
 m*totalRemainder <= faB³ *
   [11.01 + (12 +1570 z/(1-rho))/B +15/(f*x*B³)]/(1-4/b²),
 where z=Lb/B.
This is the standalone O(fa B³) cap instead of the preceding O(fa B⁴) cap, under the SAME source numerical hypotheses, provided the split-index and uninflated theorem interfaces are formally integrated. The denominator and L-value mass still rely on the original source estimates. The explicit gain and gauge normalization were not weakened.

Illustration only: B=10^6, rho=.01, r/k=1.01, z≈2.00000069, ignoring negligible 15/(fxB³) and common fill term: normalized coefficient in faB³ units is about 11.01318 vs 4,000,000.00317 in the prior split-index route, about 363,201-fold smaller. This is a scale comparison, not a statement of admissible data at B=10^6 or a new reconstructed benchmark.

Validation: 1,452 exact rational coefficient comparisons over 1<=r/k<=1.01, 0<=rho<=.5 and 2<=z<=3; zero violations of bounds. Source line-by-line derivation supplies the actual symbolic inequality. No actual matrix timing or new formal certification. Reuse: retaining pre-inflation errors through a height/covolume comparison rather than performing lossy magnitude substitution early.

Next: target the remaining denominator-budget factor 6+r/k and gauge-sum cost, or return to the actual weighted Hecke certificate if these refinements duplicate previous conditional estimates. Do not equate this standalone bound with previously reconstructed independent 1048.26974.
