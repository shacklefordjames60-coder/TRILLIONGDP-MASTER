# JShackleford CMIE: charge thin-fiber rounding to exact padded arrays

The [constrained slice count](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/cd7e4fb6c62b2d643d11fc5b13c8a48bd4bfa3c0/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-CONSTRAINED-FIBER-COUNT.md) keeps the other roots but leaves open how many newly admitted slices have no exact point. An injection controls those slices at the cost of increasing degree only on one parity.

Fix root b and an even letter j. Let Bad be the number of arrays which obey every original inequality except D_(b,j)≤H, instead satisfying H<D_(b,j)<H+1. For any integer M≥1 let A_M count exact arrays at the original cutoffs and degrees increased by 2M(P^(2(b+1))−1) on every even letter, with odd degrees unchanged. Then
```
M Bad <= A_M.
```
For odd j the reflected result has overhead 2M(P^(2(k−b−1))−1) on odd letters only.

**Injection.** Use the even-only shift S_b from the [direct cone comparison](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/4bfc84e3cec04ce74ddb8ebaf9064ccb09126397/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-DIRECT-ARITHMETIC-CONE-BRIDGE.md). It contributes at most −1 at root b at every letter and is nonpositive at every other root. Add 2M S_b to a bad array. Then move t units from row b to row b+1 in letter j for any integer 0≤t<M. Row b has received 2M(P²−1) units, so this move is nonnegative. It preserves the degree. The slope at the target is at most 1+2/(q−1)<2; at any other letter of root b it is also <2; at all other roots it is nonpositive. Thus all defects at root b have decreased by at least 2, and none of the other cutoffs have worsened. All M images are exact at the original cutoffs.

Fixed coordinates outside the pair and the pair sum distinguish the original slices after subtracting the fixed padding. Each slice admits at most one bad point, because the own-letter slope exceeds one. Once the original bad point is recovered, the shifted coordinate determines t. This proves injectivity even if the original slice had zero exact points. For the odd result, simultaneously reverse rows and shift letters by one as in the [reflection identity](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/dee91e1207714a35ce773228f88d027094a7da17/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-TWO-SIDED-CONE-CLEARING.md).

**Implication.** At the cross root b=r−1 the even-letter overhead scales as M P^(2r), with no cost to clear all roots. The odd-letter version can cost much more if the blocks are unbalanced, and an upper bound on the padded exact count is still needed. This is a charge for a single own-letter relaxation with all other inequalities kept, not a justification for relaxing all letters simultaneously. Verified 95,760 exact worst-step defect comparisons. No genuine aggregate Hecke bound or independent RH proof is established.
