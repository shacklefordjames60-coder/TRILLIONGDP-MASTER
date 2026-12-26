# Unpad the single-lift height estimate before summing over the chain

Reference [LiftVolumeHeight.lean L729–779](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L729-L779). Set B=log b, H=denominatorBudget=faB^3/(mk), A=fmbB², M=mk*directionAmount, d=targetDim. The proof at L755–761 already obtains the sum of the compression-height budget d(3A+rH) and the inverse Hecke-value budget d(10mx1+k(6H-directionAmount)). At L762–767 this is padded to d*k*(BH-directionAmount).

Retain the first sum rather than padding. Summing over the m lifts gives d*(L_height-M), where

L_height = 3fm²bB² + m(r+6k)H + 10m²x1
         = 3fm²bB² + (r/k+6)faB³ + 10m²x1.

By [Magnitudes.lean L419–422,438–442,571–577](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean), m<=2 sqrt(x), k>=100m, r=k+m-1, hence r/k<=1.01. As a=xb, f>=1, and 40x1<=b by the source scale separation (log b >= 10^6 log x1, log x1>=1), L_height <= fa*(7.01B³+12B²+1).

Use this same height allowance in the single-lift and chain-height arguments of LongForms.lean; its scalar allowance b and completion cost db remain unchanged. Before padding, c+2δ>=d*(M-L_height-2b). Combining with the previous source-wide divisibility witness E_div=310faB and retained L_short=x^99+2faB³+2E_div+2b, I=10log(1+2b²)E_div, n>= (1-4/b²)d yields

m*totalRemainder <= (L_height+2b+L_short+2I)/(1-4/b²)
                  <= faB³ * (9.01+18612/B+620/B²+6/B³)/(1-4/B²)
                  <= 10.872 faB³.

Here x^99<=a, b<=a, log(1+2b²)<=3B, b>=B, B>=10000 are retained source magnitude hypotheses. The rational scalar ratio decreases on this range. Cross multiplication at B=10000 gives 10.871206634854... <10.872. Seven exact integer comparisons at B=10000,20000,100000,10^6,10^9,10^15,10^30 pass. No actual principal-level matrices were created by these scalar checks.

Relative to the preceding 1.001 faB^4 bound, the new cap is at most 10.872/(1.001 B) <=0.0010862, about 99.89% smaller at the illustrative weakest B. The original denominatorBudget is unchanged: this removes downstream height padding, not the upstream denominator obligation. This is an analytical source-dependent refinement, conditional on the prior sharper divisibility witness and a formal re-propagation of the changed lemmas; no fresh Lean replay and no independent RH proof. The separate historical benchmark 1048.26974 versus 2 remains unchanged. Next audit hθ.exists_denominator_bound and the inverse Hecke-value height allowance before considering further reductions.
