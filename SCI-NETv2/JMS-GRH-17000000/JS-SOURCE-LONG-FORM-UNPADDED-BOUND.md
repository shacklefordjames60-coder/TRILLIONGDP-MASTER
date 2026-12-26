# Retain the two unpadded long-form contributions

Pinned reference: [LongForms.lean L139–151, L208–248](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L139-L248). Let B=log b, L=faB^4, d=targetDim and M=mainAmount. Preserve the existing denominatorBudget and original errorUnit. The source's h_nonneg at L239–242 is

0 <= c + 2δ + n'*(2 x1² b² + b) + d*(b + L - M).

Its h_completion at L243–244 bounds the completion term by d*b. Therefore directly rearranging, before the final padding via h_b_le_error, gives

c + 2δ >= d*(M - L - 2b).

This strengthens the source statement d*(M-3L) without changing any height or determinant lemma. For still tighter bookkeeping one can retain 4*(2x1²+b^(-1)) per dimension, using L126–130, and use the original scalar bound b. No claim that denominatorBudget itself was reduced.

Combine with the previous source-star refinement (JS-SOURCE-STAR-INEQUALITY-REFINEMENT.md), retaining L_short=x^99+2faB³+2E_div+2b, E_div=310faB, I=10 log(1+2b²)E_div, and n>= (1-4/b²)d. With M>=0, n<=d, the revised comparison is

m*totalRemainder <= (L+2b+L_short+2I)/(1-4/b²).

Under the same source magnitude assumptions x^99<=a, b<=a, f>=1, log(1+2b²)<=3B, b>=B and B>=10000, the right side is bounded by faB^4 * (1+2/B+18600/B²+620/B³+5/B^4)/(1-4/B²). The scalar ratio decreases for B>=10000 (all positive terms decrease, denominator increases). Exact cross multiplication at B=10000 against 1001/1000 proves the uniform cap <=1.001 faB^4. Seven exact integer checks at B=10^4,2*10^4,10^5,10^6,10^9,10^15,10^30 confirm the arithmetic. At B=10000 the ratio is about 1.00038604.

Compared with the preceding 3.001 faB^4 envelope, the new coefficient bound is about 66.64% smaller. This is an algebraic refinement of a pinned source proof, conditional on the previous sharper divisibility witness and propagation; not a formal Lean replay, not an independently proved Riemann hypothesis, and not a change to the separate 1048.26974 vs 2 benchmark. The next bottleneck is the actual denominatorBudget/heightLe_liftDeterminant_ratio: retain its existing value until the originating proof is audited.
