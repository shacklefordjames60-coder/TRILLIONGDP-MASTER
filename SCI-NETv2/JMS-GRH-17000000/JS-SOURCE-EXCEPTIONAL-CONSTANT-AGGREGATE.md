# JS-SOURCE-EXCEPTIONAL-CONSTANT-AGGREGATE (2026-12-26 22:00 ET)

Status: conditional source-derived aggregate refinement. Not a fresh Lean replay, independent RH proof, or genuine principal-level weighted matrix. Pinned upstream lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207. Extends 99bb8ef0add7e25918fe4626d643eab46eac6402, and the 17:30 normalization witness 03123588ead89608367625be9287cff41d8e32fa.

## Close the exceptional colength budget
Write B=log b. The earlier orbit checkpoint gives
C_p <= (fa/1280)*m/max(m,p)^2 + (fa/1280)*m*l0²/(kp)
       +fa/(1920*m*p)+1/(3840*m²).
Use theta(t)<=3t and sum_{p<x1} log(p)/p <= B^(1/6)+3 (57f5d071eeaa6f43bc26a301420be7a52c8fa630). The integral identity from the previous result bounds the first aggregate by 3fa/640. Thus
sum_exceptional C_p log p / (fa)
<= 3/640 + (m*l0²/k)*(B^(1/6)+3)/1280
   +(B^(1/6)+3)/(1920m)+ x1/(1280m²fa).

Actual source sizes (Sizes.lean:14–23,57–65,85–94; Existence.lean chosen ranks): x>=B^100, sqrt(x)<=m<=2sqrt(x), r>=x^5, k=r+1-m>=x^5/2 at these large scales, l0<=2592 log x, x1<=a. For x>=1, log x<=sqrt(x), and B^(1/6)+3<=4x^(1/4). Hence the three remaining terms are bounded respectively by
16*2592²/(1280*x^(13/4)), 4/(1920*x^(1/4)), 1/(1280*x).
At even the much weaker x>=10^24 each term is <=10^-6 (the actual source B>=10^12 gives x>=10^1200). Therefore
sum_exceptional C_p log p <= 0.0047 fa = (47/10000)fa.
No growth in B remains in this conditional exceptional-index component. The local gauge budget has NOT changed. The old bound fa(B^(1/6)+3)/512 grew with B.

## Replace the global exceptional index contribution only
Retain the centered translate count 32B/15+13 per target dimension and all other 17:30 coefficients. The old normalized exceptional index component was
(1/120)/B^(5/6)+(1/40)/B+(13/256)/B^(11/6)+(39/256)/B².
Using the new aggregate instead bounds it by
2*(47/10000)*(32B/15+13)/B²
= (3008/150000)/B + (1222/10000)/B².
Consequently the earlier source-dependent normalized envelope (with a separately reselected index and gauge witness) becomes
{ (5.140593+3008/150000)/B + (16+1222/10000)/B² } / (1-4/B²)
<= 5.161e-12 for B>=10^12.
At B=10^12 the bound is approximately 5.16064633335e-12, and the inequality 5161/10^15 is verified by exact rational cross multiplication. Monotonicity of the positive inverse powers and reciprocal denominator gives the universal bound. Previous rounded ceiling 6e-12 -> 5.161e-12, about 13.98% lower. The coefficient 5.140593 is unchanged and remains dominant. Do not claim the previous arbitrary source normalization witness already obeys the stronger index estimate: its interface and downstream inequalities must be rebuilt using the retained raw colength sum.

Validation: three exact small-term inequalities, one aggregate check, one exact endpoint, and ten larger-scale endpoint checks, total 15 exact rational comparisons. Scale and orbit reductions are symbolic. No formal replay or genuine pairing verification. Independent reconstructed benchmark still 1048.26974 vs 2. This numerical envelope alone cannot close the independent proof. Next audit the remaining first-factor/gluing coefficient or, preferably, isolate a formalizable minimal source transfer theorem rather than repeatedly improving padding. Reusable method: exploit cycle divisibility and a weighted prime sum to bound a local-index aggregate uniformly.
