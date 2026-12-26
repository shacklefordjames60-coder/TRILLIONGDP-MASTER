# Retain the actual source-rank denominator in the level-prime index — 2026-12-26 14:00 ET

Status: conditional source-based symbolic refinement, NOT a fresh Lean replay, genuine Hecke pairing calculation, or independent RH proof. Pinned upstream lsernau/grh-lean commit 72fead102f663d5c7a407964a13dc0cf9d977207. Extends previous 7dd5e3bd9d538c906354f3da6aa0eacb14f42fc5.

Let k be the source rank (not its representation-space dimension D_X), m the number of lifts, B=log b>=10^12, and l the sum of degrees in the last source variable. ColengthAtLevel.lean L102–114 gives k*l <= D_X*f*a. L248–278 constructs the SAME determinant-clearing certificate e=l*(rho+2). The exact identity m=2(rho+1) (ValuationAtLevel.lean L331–336) makes e=l*(m/2+1). Do not replace this witness with a new one or assume cancellation. LevelAndTwists.lean L233–238 gives log N<=30*m*B. Hence per-source-dimension logarithmic index at the level prime is bounded by
  e log N / D_X <= f*a*B*(15+30/m)*m^2/k.

Sizes.lean L67–76 supplies m^2<=4x; L101–104 supplies r<=2k; Magnitudes.lean L425–426 gives x^5<=r; the source also gives m>=10000 (LevelAndTwists L214). Thus m^2/k<=8/x^4 and 8*(15+30/m)<=121. Therefore
  E_N <= 121*f*a*B/x^4.
This is valid even with the original full-place bound on l. The earlier active-place equality would additionally divide by phi(q0)=3840, but is not needed for this refinement. Sizes L62–65 gives x>=B^100, hence E_N<=121*f*a/B^399. The earlier E_N=120*f*a*B/3840 was overly padded because it discarded k in favor of a coarse b bound. Normalization/gauge estimates and exceptional-prime divisibility witnesses remain separate; this is an INDEX bound only.

With earlier conditional exceptional contribution 14*f*a*B^(1/3) and the centered translate count (32B/15+13)D_T, the per-target-dimension index I satisfies
  2I <= f*a*[ (2*(32B/15+13)*121/B^399) + (896/15)*B^(4/3)+364*B^(1/3) ].
Divide by f*a*B^2: the level term is <= 8*121/B^400 <1/B^2 for B>=10^12. With the previously refined unchanged height and rank slack terms, the conditional normalized remainder is thus at most
  [838211754/B + (896/15)/B^(2/3) + 364/B^(5/3)+16/B^2]/(1-4/B^2)
  <= 0.000839.
All positive numerator terms decrease and denominator increases. Exact rational endpoint at B=10^12 (cube root 10^4) is below this ceiling. Previous conditional 0.13418 -> 0.000839, 99.37% reduction. This is **not** the separate reconstructed 1048.26974 versus 2 benchmark and is not evidence of new gate certification.

Validation: 3,640 exact integer checks over admissible illustrative m,x,r,k combinations and three endpoint/scalar checks, 3,643 total. The inequality itself follows symbolically from the named source bounds; the grid is not the genuine source parameter computation. All earlier conditional refinements and upstream hypotheses still require formal replay. The actual principal-level weighted pairing matrix remains missing. Faster route: the level index no longer dominates this CONDITIONAL bound. The height coefficient 838211754 is now dominant at the conservative endpoint. Investigate the height budget and upstream assumptions, or actual exceptional pairing, not further level padding. Reusable technique: keep the true dimension denominator in integral index inequalities; actual speed or memory reductions require a real computation.