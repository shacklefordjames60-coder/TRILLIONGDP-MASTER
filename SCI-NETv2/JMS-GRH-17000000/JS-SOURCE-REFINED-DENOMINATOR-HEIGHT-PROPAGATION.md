# Propagate the sharper denominator witness, retaining independent archimedean costs

Use the same twist family and per-prime clearing witness from JS-SOURCE-DENOMINATOR-WITNESS-ENVELOPE.md. Write B=log b, H_new=417*10^6 faB/(mk), M=mk*directionAmount. The stronger sum bound applies to that witness, not to every arbitrary witness of the old interface. Generalize IsDenominatorBound to the chosen sum bound or carry the stronger witness separately; do not globally replace errorUnit.

In [AlgebraicPartSize.lean L469–521](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/AlgebraicPartSize.lean#L469-L521), before the final padding the constant-family height is at most J0 - sum jetSize, with J0=x^33+8f, from L493–510. In [TwistedValueHeights.lean L879–936](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L879-L936), retain the archimedean multiplier allowance C0=f(m/k)b+3x^34. The four-factor argument bounds an inverse main-pair ratio by
J0 + H_new + 2x1 + 2C0 - directionAmount,
using the projection height (stronger sum witness), two ramified ratio factors, and the two multiplier copies; the primeSum offsets jetSize exactly as in the source. No assumption that archimedean bounds equal the new denominator bound. The product's count in L1071–1083 is 2#A=k and #B=5m; consequently the product height is bounded by 10m x1 + k(J0+H_new+2x1+2C0-directionAmount).

In [LiftVolumeHeight.lean L749–767](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L749-L767), retain 3A+rH_new, A=fmbB², before summing over the m lifts. The chain allowance becomes
L_height = 3fm²bB² + m(r+k)H_new + mk(J0+2x1+2C0) + 10m²x1.
By r/k<=1.01 and m<=2sqrt(x), the H_new term is <=838170000 faB, leading compression term <=12faB², and the explicit part of 2mk C0 <=8fa + 6mk x^34. All other residual terms
6mk x^34 + mk x^33 + 8mk f + 2mk x1 + 10m²x1
are <=142 f x^40 x1 <=f x1^100<=fb<=fa, since x1>=x>=2, mk<=6x^6, f>=1 and b>=x1^1000000. Hence L_height <=fa(12B²+838170000 B+9).

Propagate through LongForms.lean as earlier, keeping the two db scalar/completion charges, and the prior short-form bound L_short=x^99+2faB³+2E_div+2b, E_div=310faB, I=10 log(1+2b²)E_div. The same main comparison yields
m*totalRemainder <= (L_height+2b+L_short+2I)/(1-4/b²)
<= faB³ * (2+18612/B+838170620/B²+14/B³)/(1-4/B²)
<= 2.000001faB³,
under the source scale B>=10^12 (indeed log B>=10^12 constantBound). The scalar ratio decreases with B; the last cap follows by exact cross multiplication at B=10^12. Four exact rational comparisons and four polynomial comparisons passed. The archimedean 2faB³ now dominates; consider auditing its separate source estimate next. These are conditional source algebra and an interface-generalization plan, not a fresh Lean replay or a new independent proof. The historical separate numerical benchmark 1048.26974 versus 2 has not been changed.
