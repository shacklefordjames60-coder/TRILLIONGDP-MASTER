# JS — explicit denominator, test-form and untwisted-norm budgets in split endgame

Status: source-derived mathematical recombination of exact pre-inflation bounds, no fresh Lean replay, actual Hecke pairing or independent RH proof. Separate reconstructed benchmark remains 1048.26974 vs 2. This is a further standalone reduction of the split route f06bab2ff2c0b6dac3051afe2d2cae4052fe91ad, not a claim of outperforming every prior conditional route.

Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207; fetched Congruences/FitTwistsExist.lean (sum_clearingBound_add_padicValNat_le and exists_isRegularFamily), OneLift/HeckeValues/TwistedValueHeights.lean (heightLe_inv_ratio and heightLe_inv_heckeValueProd_div), OneLift/HeckeValues/AlgebraicPartSize.lean (heightLe_norm_trivialLift_sq), and identified UpperBound/Objects/LiftChains.lean log_chosenGroupOrder_le. The preceding endgame uses OneLift/LiftVolumeHeight.lean, LongForms and ShortAndEnough. B=log b, x1=exp L.

## 1. Three distinct costs previously hidden by denominatorBudget

The existing regular-family construction actually chooses the same per-prime denominator witness beta_l = clearingBound(D,l)*log(l) + v_l(classNumber of U(1) at chosenLevel)*log(l) for every j. In FitTwistsExist.sum_clearingBound_add_padicValNat_le the final step inflates this explicit earlier bound:
 H = C_* f(m/k)b B + Q,
 C_* = 4*10^6*exp(180),
 Q=(1+2t)x^999+x^4000+log(chosenGroupOrder)+x^30,
to denominatorBudget. Retain H. This needs no different family of twists and no new congruence choice; strengthen its stored bound, preserving all per-prime denominator assertions.

In TwistedValueHeights.heightLe_inv_ratio the explicit conjugate log-height bound for c0 is
 C0=f*m*b/k+3x^34
before inflation to denominatorBudget. The squared norm of the untwisted lift (AlgebraicPartSize.heightLe_norm_trivialLift_sq) has height <=P0-sum jetSize, P0=x^33+8f, before its own inflation. The proof of the latter explicitly obtains x^33 from the multiplier plus 8f from two signed norm errors. Preserve this independent cost rather than replacing it by the denominator clearing cost.

The four-factor product in heightLe_inv_ratio therefore has height <=
 P0 + H + 2*x1 + 2*C0 - directionAmount.
Here H is projection pairing budget, 2*x1 is inverse ramified ratio bound squared, 2*C0 is test multiplier conjugate height, and P0 is untwisted squared norm. The prime sums and jet size still combine to directionAmount as in the original proof. The factors do not share the same mathematical role; replacing all by a common coarse bound was only a convenience. All source test forms, denominator/projection assertions, regular-family coprimality and height identities remain required.

The main pair count 2*|A|=k and ramified pair count |B|=5m in heightLe_inv_heckeValueProd_div give the per-lift bound
 10m*x1 + k*(P0+H+2*x1+2*C0-directionAmount).
The comparison determinant height proof additionally costs 3*f*m*b*B²+r*H. Summing across the m lifts, without another inflation, yields the combined cost
 Dlift = 3*f*m²*b*B² + m(r+k)*H + m*k*(P0+2*x1+2*C0) +10*m²*x1
before subtracting mainAmount.

## 2. Explicit source-scale bound

Actual source rank bounds: m²<=4x, m<=2x, r<=3x^5, k<=r and r/k<=1.01; f<=x^12, a=xb, t=5r; x>=2, b>=x^(10^12), x1>=x^(10^6), b>=x1^(10^6). Further log(chosenGroupOrder)<=x^32 (LiftChains.log_chosenGroupOrder_le). Then Q<=x^4002, m(r+k)Q<=x^4012<=b. Also mk*P0<=x^45<=b; 6mk*x^34<=x^46<=b; 2mk*x1<=12x^6*x1<=b; 10m²*x1<=40x*x1<=b. These estimates are elementary consequence of the source sizes, not actual independent data. The main terms obey
 3*f*m²*b*B²<=12faB²,
 m(r+k)*C_* f(m/k)bB <=8.04 C_* faB <=9 C_* faB,
 m*k*2*f*m*b/k <=8fa.
Thus Dlift<=12faB²+9 C_* faB+8fa+5b. Restoring the source chain scalar and auxiliary completion terms gives lower-form deficit V<=Dlift+2b.

The previous upper short-form route after gauge split has U=x^99+2faB³+2E_G+2b, E_G<=240faB. Use x^99<=b. Index E_I<=157faB remains unchanged. With rho=f/(N-1)<=1/2, z=log(1+2b²)/B, fill=1-4/b², the standalone main comparison now gives
 m*totalRemainder <= faB³ *
   [2 + (12+1570z/(1-rho))/B + (9C_*+480)/B² + 8/B³ +10/(f*x*B³)]/fill.
This is the same-source split route's leading factor 2 instead of 9.01. The exceptionally large C_* is retained, not handwaved: for B>=exp(300) its contribution 9C_*/B²<=36*10^6 exp(-420); other corrections similarly vanish at the source's much larger scale. E.g. at illustrative B=exp(300), z<=3 and rho<=1/2, total nonleading terms excluding fill are bounded by about 4.86e-127 (conservative rounded), not an actual source data instance. The remaining 2faB³ comes from the two archimedean short-form terms; it is not a Hecke colength term.

594 exact large-integer polynomial-envelope comparisons, zero discrepancies. The explicit source line audit is the mathematical derivation; no fresh formal replay or actual weighted pairing. Prior source-derived routes may have independently reduced the short-form costs further; next inspect those two exact source terms and compare with recorded work, rather than tune the now-subleading denominators. This method removes unrelated budget inflation without changing the witness construction and can be reused in certified height arithmetic after formal integration.
