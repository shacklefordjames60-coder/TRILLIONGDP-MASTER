# JS-SOURCE-GLOBAL-REMAINDER-COEFFICIENT

2026-12-28 23:30 ET. Follows JS-SOURCE-SPLIT-DENOMINATOR-BUDGET (6727da389d435838a06ae5056781ce938f6acaa6). Source-derived propagation of retained error terms through the final main inequality, not an independent RH proof or a new value of the reconstructed Hecke benchmark.

Pinned upstream 7debf309b516d638efd26ab3da8f8975bae00ac5:
- src/New/Reduction/ShortAndEnough.lean: span_short_integralRamified_eq_top retains x^99+4 errorUnit+2b immediately before replacing it by f a log^4 b; enough_forms and indexLe_normalizedPoincare.
- src/New/Determinant/Twist/LongForms.lean: exists_hasSmallRatios_heightLe_liftDeterminant_div; exists_chainDeterminant_one_div_eq; heightLe_prod_liftDeterminant_one_div; heightLe_chainDeterminant_one_div; covolume_add_index_nonneg_of_auxiliary_extension; mul_completion_cost_le.
- src/New/Reduction/MainInequality.lean: star_inequality, proof before final absorbing step uses 56 f a log^4 b.
- src/New/Reduction/Data/Magnitudes.lean: hundred_mul_m_le_k, k_le_r, k=r+1-m, m<=2 sqrt(x), scale_inequalities_small.
- src/New/OneLift/LiftVolumeHeight.lean and earlier split source budget checkpoint: C<=B, x1<=B (both used in source liftDeterminant_height_budget_le), E0<=B (AlgebraicPartSize), Bp<=Bl<=B as previously derived. Same constructed twist family carries the refined bounds. No claim of a strengthened arbitrary IsRegularFamily.

Let L=log b>=128, F=f a L^4, E=f a L^3, B=E/(mk), A=f m b L^2, C=f m b/k+3x^34, E0=x^33+8f, h=directionAmount, M=mainAmount=mk h. Use d=targetDim>0, n independent forms, alpha=n/d>=1-4/b^2. Source f,x>=1, a=xb, b>=x^100000, L>=exp(6400). Denote totalRemainder by R. The old proof bounds mR<=56F before replacing 56 by L.

The exact error in the short-form bound prior to absorption is S=x^99+4E+2b. The previous split-lift estimate per dimension is 3A+r Bp+10m x1+k(E0+Bl+2C+2x1-h). Multiply over all m lifts; the quotient ratio contributes at most b per dimension, and the auxiliary completion at most b per dimension by LongForms. Thus retain the lower bound
  c+2 delta >= d (M - H)
  H=3m A + m r Bp + 10m^2 x1 + mk(E0+Bl+2C+2x1)+2b.
This reproduces the source product-formula step with sharper intermediate heights, including the exact main amount cancellation. The same proof direction allows replacing only the final bound on source spanning forms by S, via the existing proof up to h_error_budget, not changing the forms or the index proof.

The upper bound is c+2 delta <= n(M-mR+S)+2d I, where
  I=10 log(1+2b²) E.
Combine and divide by n>0:
  mR <= S + (H+2I)/alpha - ((1-alpha)/alpha) M.
Since M>=0 and alpha<=1, the last term is nonpositive. Retaining it would be better where data are available.

## Uniform coefficient
S/F<=4/L+3/L^4<=5/L. Since k>=100m, r/k<=101/100 and 10m/k<=1/10. Also Bp,Bl,E0,C,x1<=B, so
  H/F <= 12/L² + (101/100+1/10+6)/L + 2/L^4 <= 9/L.
Here 3mA/F=3m²/(x L²)<=12/L²; coefficient 6 counts E0, Bl, 2C and 2x1. The actual Bp,Bl are much smaller than B, but even this coarse relaxation suffices. Because b>=1 and log 3<2, log(1+2b²)<=2L+2; therefore 2I/F<=40+40/L. Also alpha>=1-1/L, since 4 exp(-2L)<=1/L for L>=128 (exp(2L)>=2L²>=4L for L>=2).
Consequently
  mR/F <= 5/L + (40+49/L)/(1-1/L)
          =40+5/L+89/(L-1)
          <=40+96/L <=41.
The penultimate inequality reduces to 89L<=91(L-1), which holds for L>=128. This is an explicit strengthening from 56F to 41F of the intermediate global remainder bound (15/56 =26.7857% smaller upper-bound coefficient). The leading 40 coefficient arises solely from the two index charges for the translate budget and cannot be removed just by making S and H tiny under this inequality. It is a floor of this *upper-bound expression* if these index bounds are used, not a lower bound on the actual remainder, rank or optimal constant.

Validation: 4,096 exact integer cross-multiplications for each of the coefficient, H and S inequalities, at integer L=128..4223, 12,288 checks total, no discrepancies. The algebraic monotonic inequalities cover the admissible real L; tests are regression only, not source theorem replays. No full matrix or genuine exceptional-prime pairing calculated.

The source theorem star_inequality already proves the weaker asymptotic estimate mR<=F L by absorption; the constant improvement does not by itself prove an improved asymptotic exponent or settle independent RH. The finite reconstructed benchmark remains 1048.26974 versus target 2. To get a substantial reduction now, trace the dominant translate index term: ShortAndEnough uses IsSpread.exists_card_mul_finrank_le_and_le_finrank_biSup_map with spread 3/(16b²), codimension <= b^-8, near-full rank. Investigate exact rank-aware/greedy coverage or a lower-cost selected-subspace index certificate, then assess whether those source hypotheses can be verified on genuine data. Do not re-optimize scalar clearing or present 41 as the finite Hecke benchmark. Reuse: direct recombination of independently bounded errors through determinant product-formula inequalities, with formal integration required.
