# JS — direct local gauge budget without logarithmic or congruence inflation

Status: source-derived mathematical route preserving the original submodules and gain. New wrapper/inequalities are not compiled Lean, no genuine weighted Hecke pairing or independent RH proof. Separate reconstructed benchmark 1048.26974 versus 2 remains unchanged. Continues 0b96724aa811e60311e0b76a9f30fa5aadb61373 (uninflated split endgame), not a claim of improvement on every other prior conditional mode.

Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207; newly read UpperBound/Divisibility/JetExponent.lean (collisionSum_le, mul_collisionSum_le_loss, le_divisibilityBound), MarkedPrimes.lean (card_mul_transferExponent_add_sum_lowColumns_le), LocalDivisibility.lean (gaugeLe_restrictedChain_collisionSum, gaugeLe_pow_collisionExponent_smul, gaugeLe_restrictedChain_of_isFullMark, exists_colengthDvd_gaugeLe_compositeLift). Reduction/Data/AdmissibleData.lean (n, t, k, a, rank bounds), Sizes.lean and LevelAndTwists.lean as in previous index checkpoint. Let B=log b, L=log x1; r_p=ceilLogLifts p, distinct from target rank r.

## 1. Retain the actual jet accounting

In JetExponent.le_divisibilityBound the source obtains the noncollision term f*(5*u), u=a/(p*m), then uses B²>=5 to replace it by faB²/(mp). Keep 5fa/(mp) instead; all earlier placewise and counting estimates are unchanged. Thus the local divisibility lower bound becomes gain/m - collisionSum + marked surplus - 5fa/(mp).

For unmarked nonexceptional p, the source collisionSum_le gives:
- p not congruent to ±1 modulo m: all collisions have e>=r_p+1 by the source h_far proof, and m<=p^r_p, so m*collisionSum<=2fa/p.
- p congruent to ±1 modulo m: positive e suffices, so m*collisionSum<=2mfa/p.
Summing the sharpened jet bound over all m lifts yields gauge allowance <=7fa/p in the first case, or (5+2m)fa/p in the second. The crude scaled branch p^j, j=ceil(2mfa/p), pays all collisions, leaving <=5fa/p gauge error.

## 2. Full marked branch

MarkedPrimes proves first the actual placewise inequality r_p*lowColumns(j,sigma)<=a/(mp)+a/x1 if sigma is an a-place, and <=a/(mp) otherwise. Sum over induced places. Retain the exact transfer term #Lambda*nu, nu=r_p*f*(n_m+r_p), rather than inflating everything to loss/m. On a full mark, collisionSum=0 and piPrimeValuation=1; the a-place surplus cancels low-column cost as in LocalDivisibility. Summing over m steps with the new jet term gives gauge allowance
  G_full <= m*#Lambda*nu+(#placesInducing Lambda+5f)*a/p
         <= m*f²*r_p*(n_m+r_p)+6fa/p.
The transfer can be bounded directly by fa/p. The original source sizes have m²<=4x, f<=q1<=x^12, target rank r<=3x^5, k<=r, t=5r, and n_m=k+m(t+1)<=35x^6 for x>=1; r_p<=m<=2x. Therefore
  m*f*r_p*(n_m+r_p) <= 148 x^19 <= x^27 <= a/x1
for x>=2 (2^8>=148; x1>=x^(10^6), b>=x1^(10^6), a=xb). Since p<x1 the transfer <=fa/p. Consequently G_full<=7fa/p. This is a direct size proof, not assumed uniform exceptional orbit data. Both the full-mark and p^j branches have gauge <=7fa/p, so their sum module Y^m M+p^j M has the same gauge bound for chain data by ultrametricity. Use the very same submodule as the original colength theorem. Index error remains separately bounded from the earlier 157fa B result.

## 3. Global gauge sum

A uniform explicit allowance can now be G(p)=7fa/p + 2mfa/p*indicator_{p≡±1 mod m} on all small nonsplit primes (loose enough for all three cases above), original 2mfb at level N, zero elsewhere. For all primes below x1, the previous elementary factorial lemma bounds sum(log p/p)<=L+3. For the congruence subset, represent p=mc±1 with 1<=c<=x1, m/p<=2/c (source exists_mul_sub_one_eq_or_mul_add_one_eq). Summing each sign separately gives
  2m Σ_{±} log p/p <= 8 L (1+L).
For level N, previous source inequality log N<=24m B+sqrt(B) and m²<=4x give 2mfb log N<=fa(192B+4/B^(99/2)). Thus without any prime-distribution theorem,
  E_G=Σ G(p)log p <= fa[192B+8L²+15L+25] <= 240faB,
using B>=1, L^6<=B, x>=B^100. This is an explicit sparse gauge upper bound; the old gauge error unit was faB³. It does not set either error to zero, and it retains the level term.

## 4. Effect on prior standalone endgame

In ShortAndEnough.span_short_integralRamified_eq_top retain upper exponent U=x^99+2*errorUnit+2*E_G+2b; the two archimedean contributions still cost 2faB³ and only the rational normalization cost uses E_G. With previous determinant loss V and E_I<=157faB, rho=f/(N-1), z=log(1+2b²)/B, fill=1-4/b², the same source comparison gives conditional
 m*totalRemainder <= faB³ *
   [9.01 + (12+1570z/(1-rho))/B + 480/B² +15/(fx B³)]/fill.
The leading standalone coefficient is 9.01 rather than 11.01; this is independent of any further denominator-budget improvement. It is still a source-dependent bound, not a change to the reconstructed 1048.26974 or a proof. Other earlier source-dependent refinements used different scale inequalities; combine only after proof-interface compatibility.

Validation: 1,998 integer polynomial-envelope comparisons for x=2..1000; 11,741 ceiling-log checks for m=2..60,p=2..200 (arithmetic bases, not all primes); 216 exact global gauge scale comparisons. Zero violations. The symbolic proof and source inequalities provide the general results; finite checks do not establish real Hecke data. No actual runtime measurement. Reusable method: eliminate blanket logarithmic factors from error accounting when a more precise local inequality is already available.

Next: the remaining denominator factor 6+r/k and actual weighted pairing are more consequential than further shrinking this gauge term. Audit whether the earlier denominator-bound work can be integrated into this split route, or switch back to constructing the genuine witness if no substantially new step is possible.
