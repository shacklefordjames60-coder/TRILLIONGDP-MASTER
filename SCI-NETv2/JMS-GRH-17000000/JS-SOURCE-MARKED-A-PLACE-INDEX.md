# Count marked a-places, not all infinite places, in exceptional-prime colength — 2026-12-26 17:00 ET

Status: conditional source-derived symbolic refinement of the actual product-cost aggregation, not a new formal replay, genuine exceptional Hecke matrix, or independent RH proof. Pinned upstream lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207. Extends 6cf97a76e7b6f11431edbac11e67ee7385d3dd99.

LocalDivisibility.lean L294–324 bounds the raw exceptional scaled-operator product cost
  C_p = m*sum_{l in Lambda} [12 A_l/(m p) + j_p/(m^2 f)],
where j_p=ceil(2mfa/p), A_l=heckeScalingExponent l. L331–355 constructs the actual product colength witness with this sum before enlarging it to loss p. No change to the actual local operator or gauge budget is proposed.

MarkedPrimes.lean L57–63 says every marked prime is induced by an a-place, and Lambda is disjoint from its star. L94–99 gives sum A_l=a*U, U=number of a-places inducing a prime of Lambda. The map inducedPlace from these U a-places onto Lambda is surjective, so #Lambda<=U. Let T=#aPlaces. At the actual exceptional predicate, the translation tau -> placeOfInt(-p^o0)*tau preserves the a-place set and induces the star of the original prime, by MarkedPrimes L241–245, with o0 odd. This group translation is injective and carries the U marked a-places into the disjoint complement. Hence 2U<=T, whether or not the mark is full. For the selected full mark this argument also permits equality, but equality is not required.

Using the actual witness cost and j_p<=2mfa/p+1,
  C_p<=12aU/p + U*(2a/p+1/(mf))
     <=15aU/p <=15aT/(2p),
since p<x1<=a<=mfa. PrimeSums.lean L75–85 gives f=T*phi(q0), phi(18480)=3840. Therefore C_p<=fa/(512p) at the named parameters, versus the previous common 7fa/p allowance. The earlier count across all places was wasteful; retain the exact active-place support. This is a sharper upper bound on colength for the same product witness, not on gauge, and does not construct the individual edge matrices. Formal replay should retain the raw product sum in L340 and use the new estimate in L353–355, then pass a separate colength budget through ShortAndEnough.

Combine with the factorial prime summation bound sum_{p<x1} log(p)/p<=B^(1/6)+3 (57f5d071eeaa6f43bc26a301420be7a52c8fa630), and centered translate count (32B/15+13)D_T:
  2 I_exc/(faB^2) <= (1/120)/B^(5/6) + (1/40)/B + (13/256)/B^(11/6) + (39/256)/B^2.
Level-index and height/slack terms unchanged from the previous checkpoint. Conditional remainder envelope is therefore
  [(759.101+1/40)/B + (1/120)/B^(5/6) + (13/256)/B^(11/6) + (16+39/256)/B^2]/(1-4/B^2)
  <=0.000000000760
for B>=10^12, by exact rational endpoint and monotonicity. Previous 0.000000003836 -> 0.000000000760, 80.19% lower. The exceptional-prime colength coefficient improved 7/(1/512)=3584x; this is an analytic budget reduction, not measured performance.

Validation: 114,157 exact integer and rational checks of finite paired marks, raw cost/rounding inequalities and endpoint. The actual a-place translation and scaling sum come from the pinned source, not from those fixtures. The genuine weighted matrix is still missing and the separate reconstructed independent benchmark remains 1048.26974 vs 2. A full formal replay of the refinements remains outstanding. Next dominant term is the independent short-chain/gauge height budget, not exceptional index. Reuse: bound product index costs by actual marked support rather than total arithmetic dimension.