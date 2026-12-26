# Use actual weighted determinant counts in the first-factor and gluing height — 2026-12-26 16:00 ET

Status: conditional source refinement that requires reselecting the common integral scale and formally replaying the modified interfaces; not a fresh Lean proof or independent RH proof. Pinned upstream lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207. Extends 57f5d071eeaa6f43bc26a301420be7a52c8fa630 and first-factor analysis 5c45b82acc06914d6e609ac52675f955b6d1098d.

Let q_j = sum_tau card(DetIndex j tau), the genuine total determinant count, rather than the padded q=f*(b+offWeight+(m+1)gap) used in FirstFactors.lean L666–668. ExchangeData.lean L330 gives card(DetIndex j tau)+firstFactorCharExp j=liftWeight j tau, hence q_j<=sum_tau liftWeight j tau. The b-place count is <=T=towerDeg, f=T*phi(q0), phi(18480)=3840 (FieldsAndPlaces L351–369, earlier active-place checkpoint). Other weights equal a/x1<=b/x, and (m+1)gap<=b/x by the previous source scale inequalities. Thus
  q_j <= fb*(1/3840+2/x) <= fb/3800
because x>=B^100>=729600. The improvement applies to the fixed q0 named above.

FirstFactors L157–190 and L483–507 have an equality hypothesis specifying padded q. Generalize their elementary size calculation to the actual bound q_j, preserve h_detCount in L667, and choose the same type of integrality witness as L672–739; reselect the common scale from the strengthened existence result. L401–419 already accepts any upper bound on total determinant count in the polynomial norm. Its size expression before padding is
  4 log G0 +4x^30+6x1 +72fm^2 log M +(6n+9(12m+1)q_j)log M,
where n<=(10m+1)q_j, m>=2, log M<=22B. Hence last term <=176*22*fmbB/3800. Remaining terms <=.002 fmbB: each of 14x1 and 1584fm^2B contributes <=.001 fmbB, using log G0<=x^32<=x1, m<=x, b>=x^5000 and b>=x1^1000000. First-factor squared norm logarithm <=1.1 fmbB.

GluingMaps L650–702: LineCoordinates L365–400 identifies each colsPlus sum with the corresponding determinant count, so sum the actual counts rather than replacing every place by b. The same denominator exponent inequality gives e<=3m q_j+f t^2 gap. At source scales t=5r, gap=2r^8, r<=3x^5, m<=x, b>=x^5000, the exact polynomial inequalities yield t^2 gap<=b/10^6; card FirstFactorIndex=r+9m+1<=13x^5<=b/10^6; halfGap*(6m+1)<=7*3^8*x^41<=b/10^6 (ExchangeData L448 and previous flat-index count). Thus
  e <= fmb(3/3800+10^-6),
  a_g <=12fmb log M/10^6,
  R_g <=2fmb/10^6.
The remaining gluing expression 2e log M+2a_g+2R_g+5b+log G0, divided by fmbB, is bounded by 44*(3/3800+10^-6)+528*10^-6+4*10^-6+6/B <0.04 for B>=10^12. Preserve the same maps and witness structure; no assumption about actual measured class counts, actual weighted matrix, or improved gauge is made.

Combined first-factor and gluing squared-norm logarithm <=1.14 fmbB. With the previously proposed paired conjugate adjoint, summing across m lifts and m^2<=4x yields <=5faB+fa, including the prior m(log G0+2log h_k)<=fa. This replaces 41000faB+fa, not the unrelated denominator height. Re-propagating the previous conditional remainder expression yields
  [(7228+448/5)/B+(448/15)/B^(5/6)+182/B^(11/6)+562/B^2]/(1-4/B^2)
  <=0.00000001031
for B>=10^12 (sixth root 100), by monotonicity and exact rational endpoint. Previous 0.0000000513 ->0.00000001031, 79.90% reduction. The first-factor/gluing chain allowance coefficient is over 8200x tighter than its earlier bound, not measured runtime.

Validation: 30 exact integer and rational scale/endpoint checks. All polynomial estimates follow from source inequalities, not from the fixture grid. The separate reconstructed benchmark remains 1048.26974 vs 2. Actual exceptional-prime weighted pairing and all revised interface replays remain missing. Next: audit the remaining scalar height/slack and actual exceptional operator rather than treat this source-dependent tiny coefficient as an independent proof. Reusable idea: retain the actual weight distribution rather than multiplying the maximal local count by every place.