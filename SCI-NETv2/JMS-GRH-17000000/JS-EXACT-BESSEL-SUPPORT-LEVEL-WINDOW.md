# JShackleford / Miles — exact Bessel support and a safer level-window shift
2026-12-27 06:30 ET. Source-dependent symbolic construction refinement; no independent RH proof, actual Hecke matrix, or fresh Lean replay.

Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207: New/Spanning/Unfolding/FillingAdmissible.lean (card_besselSystem_le_add_pow, card_besselCoord_mul_factorial_le, abs_log_mainSecondMoment_div_identitySecondMoment_sub_le, mainSecondMoment_div_identitySecondMoment_mem_Icc); New/UpperBound/Objects/Columns.lean (columnCount); New/Reduction/Data/AdmissibleData.lean (logLevelMin), LevelAndTwists.lean (logLevelTarget), Existence.lean, and New/UpperBound/Size/ArchimedeanSize.lean (mul_jetSize_sub_mainPrimeSum_sub_le). Predecessor 3d768fc9ad29b775683bc26c27af1033b8788b82.

## Actual support of the Bessel dimension
The source proof of card_besselSystem_le_add_pow computes the exact local dimension choose(k+columnCount(v,1)-1,columnCount(v,1)). The degree equals a at a-places and 0 elsewhere. Therefore the Bessel tensor dimension d_B is exactly
  binom(k+a-1,k-1)^T0,
where T0=#aPlaces=towerDeg(s), rather than the padded exponent f. In particular all other local factors equal 1, even the b-places. This is a separate support refinement from the minimal b-place selection; do not change the definition of a-places.

Because f>=3840 T0, k+a<=2xb, k<=x^6 and log x<=B/10^12, we obtain
 log[d_B ((k-1)!)^f]/(fkB)
 <=(1+2/10^12)/3840+6/10^12 <0.000261.
The source's prior coefficient was 5/4.

## Quantitative window slack and required construction change
The actual second-moment logarithmic error in FillingAdmissible, before padding by fkB/4, is bounded by the sum of:
 |f(m-1)(varrho*G+log(sqrt(rd_E)/(2pi)))-m sum_v log(weight_v)|,
 log(1+b^-9), m*(m sum_v log(weight_v)+fr/x), fk*sqrt(B),
where varrho=(m-2)/2 and G=log(M rd_E/(2pi)). At existing scales 0<=G<=23B, 0<=log(sqrt(rd_E)/(2pi))<=B, sum log weight<=fB, so total <=14fm²B+fm r/x+1+fk sqrt(B). Divide by fkB and use m²<=4x, k>=x^5/2, r/k<=2, m<=2sqrt x:
  error/(fkB)<=112/x^4+4/(sqrt x B)+1/B+1/sqrt B <=0.000002
for B>=10^12 and x>=B^100. This does not change N or the mass and degree estimates used by the source; it simply retains their actual error.

Consider choosing the level window at m(w+G)-G-cB with c=6.0003 rather than c=7.5. At the exact same second-moment expansion the center changes to fk(log M-cB)+log[d_B((k-1)!)^f], while the error stays <=0.000002 fkB. Hence the upper log ratio stays <=fk(log M-6B) since 0.000261+0.000002<0.0003. Its lower bound is >=fk(log M-cB-0.000002B)>11fkB by log M>=19B and nonnegative log dimension-factorial term. Both original admissible filling moment bounds survive. The changed level target is still in [mB,24mB]: it increases the old lower target but is <=mB+(m-1)23B-cB, which is below 24mB. The same prime-window existence proof applies at every large x.

This is a proposed replacement construction, NOT a property of the previously fixed admissible D. Rebuild logLevelMin, logLevelTarget and their window lemmas, choose N before constructing the Data witness, substitute c in the second-moment formula and recheck downstream use of the unchanged filling moment inequalities. Without that re-selection there is no permission to shift the level after the fact.

## Archimedean propagation
From the exact a-place level compensation, retain
  m(1+log a/2)+a(G+cB).
With M<=b^22 and rd_E<=x^12, G<=22.001B. The first term <=10^-6 aB using m<=2sqrt x, a=xb and log x<=B/10^12. Therefore per a-place excess <=28.001301 aB, aggregate <=(28.001301/3840)faB. Unlike the b-place support, T0 itself is fixed, so do not replace it by the sparse subset.
Retain the prior short-form bound 2*10^-9 faB. Three other short-chain terms from 17:30 (75fmbB, 7x^70, 120fxhB) can each be bounded by fa using x>=B^100, h<=x^41 and b>=x^5000. Thus move them to the constant term rather than charging each 10^-6 faB. New short/chain B-linear coefficient K=28.001301/3840+2*10^-9, plus 3fa. Combine with 06:00 crystalline/gauge/index formula:
  [(K+0.00000161+(64/15)*A)/B +140/B^(5/3)+(19.72+0.031282+26*A)/B²]/(1-4/B²)
  <=7.296e-15,
B>=10^12, A=21/100000000. Endpoint 7.295913488501287e-15, monotonic afterward. Prior cap 8.345e-15 (12.57% tighter). This numerical improvement is secondary to identifying the actual support and safe parameter shift.

Validation: 363 integer symmetric-power dimension fixtures, including 11 zero-degree dimensions, and 20 exact scale and envelope comparisons; 394 checks altogether. General identities and inequality are symbolic and source-dependent. No new Lean replay, no actual principal-level weighted pairing. The independent reconstructed benchmark remains 1048.26974 vs target 2. Reuse: exact tensor support and quantitative slack accounting before selecting a parameter. Next: determine if the remaining moment requirement M/b^6 is sharp in the source's filling estimates; if not, a stronger parameter shift might be possible, but this requires a downstream audit, not guessing at a new level.
