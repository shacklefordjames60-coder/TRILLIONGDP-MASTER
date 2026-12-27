# JShackleford / Miles — exact kernel growth radius and cleared unit columns
2026-12-27 04:00 ET. Source-dependent symbolic refinement. Not an independent RH proof, genuine matrix measurement, or fresh Lean replay.

Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207:
- grh/src/New/UpperBound/Kernels/DefiniteKernelSize.lean, norm_map_eval_le_of_isHomogeneous (192), hasConjugateGrowth_of_isHomogeneous (228–244), norm_modKernelScale_mul_modKernelStdSpace_le (282–319), IsModKernelScale.norm_map_le (346).
- grh/src/Lib/Adelic/Reduction/FirstMinimumShortBases.lean, shortBasisConst (845).
- New/OneLift/ComparisonOperator/LineCoordinates.lean, constantRows, prod_sum_norm_sq_le_M_pow, hasWeightNormSqLeIf_stackedDet, FirstFactors.lean size wrapper.
- LevelAndTwists.lean (x^-13<=Omega<=1), Sizes.lean (rank and level sizes).
Predecessor 7bf23ebb01a9f79c284f74e7aed6c8717602efd7.

## Exact radius is justified by the actual jet proof
Denote the fixed quadratic prime P.d by dK, the polynomial degree by n, B=log b, M the principal level, Omega the source's positive scale. The original source requires the bound on Q on the polydisc radius M^4. Inspect the actual proof rather than simply choose smaller points. The growth premise is sum_i |sigma(z_i)|² <= T(2n+2)R where T=M^4 dK²/Omega. Define rho_n²=T(2n+2), i.e.
  rho_n=M²*dK*sqrt((2n+2)/Omega).
Every coordinate then satisfies |sigma(z_i)|²<=R rho_n²<=(exp R rho_n)², the same elementary inequality as in the source. Its lemma norm_map_eval_le_of_isHomogeneous already accepts an arbitrary radius rho and scales by t^n. Take t=exp R and the exact rho_n: the bound on Q on radius rho_n suffices for the same HasConjugateGrowth with exponent n and the *same B_Q*. Use this in norm_modKernelScale_mul_modKernelStdSpace_le and the IsModKernelScale wrapper; the remaining jet, residue-ring and integral scale bounds are unchanged. No rescaling of the actual integral kernel, or alteration of its p-adic requirement. This is a specialization of the actual growth argument, not merely a heuristic radius reduction.

Earlier n<=x^15 b, dK<=x, Omega^-1<=x^13, M>=b^20. Thus rho_n²<=M^4 x^31 b for x>=10^28. With R_rows<=x^6, log(R_rows*rho_n²)<=4log M+B+37log x<=89.001B, instead of 176.001B. The real short-basis bound in FirstMinimumShortBases is 6(q1*dK)(f*card FlatIndex)^2. Using q1,f<=x^12, card FlatIndex=6m+1<=13sqrt x, dK<=x, this is <=1014 x^38<=x^39<=b<=rho_n (Omega<=1, M>=b^20). Therefore all specialized entries of Y and z really meet the smaller bound.

## Preserve cleared unit columns and sum over lifts
LineCoordinates.constantRows and the cleared matrix Z show: for h<posRank, the retained positive-index columns h,...,posRank-1 each have one unit entry among the constant rows (h+a), zero elsewhere because bottom rows are the zero block in those columns. Their squared lengths are exactly one. At the maximal height no such columns remain. Only |AddedIndex j|=12m+1-j columns contribute a factor R_rows*rho_n². Retain that count in the same determinant-to-Weyl norm inequality; the constant-row pattern is source data. Summing over j=1,...,m gives exactly (23m²+m)/2, so the mean column count <=11.5005m for m>=1000.

With q_j<=fb/3839 for every lift and the previous hook contribution at most 20.022042004 m q_j B, the average per-lift bound including the previous 0.002 first-factor and 0.04 gluing terms is
  (20.022042004+89.001*11.5005)/3839+0.042
  =0.31383590583589... <0.315
times fmbB. Summing m lifts and using m²<=4x in the previously conditional paired-adjoint interface gives 1.26faB in place of 2.40faB; retain +fa separately. No sparse-subsequence restriction. With A=21/100000000 as earlier,
  [(1.400593+(64/15)*A)/B+(16+26*A)/B²]/(1-4/B²) <=1.401e-12
for B>=10^12. Previous conditional envelope 2.541e-12, approximately 44.86% smaller.

Validation: 1328 exact rational and integer checks, including 1024 exact finite sums over j, scale inequalities and 11 envelope endpoints. The general radius and unit-column arguments use source definitions and elementary inequalities; no fresh Lean replay or genuine scalar height measured. The independent reconstructed benchmark remains 1048.26974 vs target 2. Formal propagation through the smaller-polydisc kernel interface, reselection of the integral-and-small witness, actual principal-level pairing and the independent proof remain outstanding. Practical reuse: retain the exact growth radius dictated by a norm inequality and omit unit columns from product norm estimates. Next: audit whether choosing a smaller ball radius naturally in the jet norm itself can further reduce the bound without altering integrality; or move to an independent symbolic proof route if the remaining source refinements are only cosmetic.
