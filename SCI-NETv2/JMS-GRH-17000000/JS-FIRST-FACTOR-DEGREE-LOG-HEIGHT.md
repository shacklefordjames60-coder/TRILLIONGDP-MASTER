# JShackleford / Miles — retain the determinant-degree logarithm in first-factor height
2026-12-27 03:00 ET. Source-dependent symbolic refinement; not independent RH, not fresh Lean replay.

Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207: FirstFactors.lean firstFactorSize_sq_le_exp (157–190), weylNormSq_stdClassSum_stdClassSum_le (483–507), exists_isIntegralAndSmall_leftSideSeries (665–739); GluingMaps.lean 650–702; Sizes.lean; Existence.lean eventually_exists_data; OneSidedBound.lean eventually_primeRemainder_natCast_le. Extend 07f4f94f3d3202eb6ef20c941a7ad576a52995bf and cf922ebb210cd6f293e97301590a1fa45fd68ccb.

## Avoid changing the source's quantifier
An apparent faster mode is to restrict x to exact squares of powers of two, thereby making m²/x=1 rather than its upper bound 4. However, the downstream one-sided prime-remainder estimate is eventual for *every* sufficiently large natural x, not just that sparse subsequence. The gap between successive such squares is a factor four. No estimate transferring the required small error across those gaps is available, so discard that shortcut. Keep m²<=4x.

## Keep the actual logarithm of n
Write B=log b, a=xb, and q_j=sum_tau card(DetIndex j tau). In the actual polynomial and kernel construction, H is a positive integer with H<=(n^n)^3, and n<=(10m+1)q_j. The source's numerical inequality pads H by M^(3n) using n<=M. It is unnecessary to pad this factor: its squared norm contributes 2 log H<=6n log n, not 6n log M. Keep n<=M for any other theorem requiring it. Handle n=0 directly (H=1). The class-sum, integrality, and kernel scales need not be changed to derive this scalar estimate.

By the December 26 16:00 endpoint, q_j<=fb*(1/3840+2/x)<=fb/3839 for x>=10^28. Using f<=x^12, m<=2sqrt(x), n<=11mf b<=22x^(25/2)b<=x^15 b, hence log n<=B+15log x <=1.001B under the previously used log x<=B/10^12. Here m>=1000, so (10m+1)<=(10.001)m and (12m+1)<=(12.001)m. Retain log M<=22B for the coordinate factor, rather than claiming it can also be reduced. The dominant first-factor squared-norm logarithm:
  6n log n + 9(12m+1)q_j log M
  <= [6*10.001*1.001+9*12.001*22]m q_j B
  = 2436.264006 m q_j B
  <= (2436.264006/3839) fmbB.
The other terms have the unchanged prior bound 0.002 fmbB, so the first-factor cap becomes 0.6366090144 fmbB, rounded upward. The previously checked gluing allowance 0.04 fmbB stays unchanged. Combined bound <0.68 fmbB, instead of 1.14 fmbB. This is about a 40% smaller conditional bound per lift, not a measured norm.

Across m lifts, with the previous conditional paired-adjoint interface and m²<=4x, replace 5faB by 2.72faB; retain its separate +fa term. Other contributions from the 17:30 and 02:30 checkpoints remain unchanged. The new normalized conditional envelope is
  [(2.860593 + (64/15)*A)/B + (16+26*A)/B²]/(1-4/B²)
  <=2.861e-12
for B>=10^12, A=21/100000000. The envelope improves from 5.141e-12, about 44.35%. This is not the independent benchmark, which is still 1048.26974 vs target 2.

## Validation and limits
233 exact rational/scale comparisons, including 73 sample scales with three elementary inequalities each, logarithm coefficient, first-factor and combined bounds, and 11 global envelope endpoints. The inequalities are derived symbolically; large scale samples are cross-checks, not proof of the source. The source size interface must retain actual q_j and direct n log n, reselect its integral-and-small witness and formally propagate to gluing and paired adjoint. No real Hecke matrix or independent proof. Reusable numerical technique: keep the actual polynomial degree in denominator growth instead of substituting a much larger ambient modulus. Next: inspect LineCoordinates and exact denominator degree from the homogeneous determinant-product proof, separating common scalar and local powers; avoid claims that follow only for a sparse subsequence.
