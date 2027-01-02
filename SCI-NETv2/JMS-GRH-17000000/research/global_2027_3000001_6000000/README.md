# JMS-GRH-17000000 — Checkpoints 3000001–6000000
JShackleford project attribution | 2027-01-02 | NOT_CERTIFIED
Interpreted "3-6" as continuation from checkpoint 3000000. This phase derives sharper scalar bounds conditional on the pinned source results, not an independent RH/GRH proof.

## Source correspondence and rank-one obstruction
Inspected pinned upstream leanprover-community/riemann-hypothesis commit 7debf309b516d638efd26ab3da8f8975bae00ac5:
- src/New/Congruences/FitTwistsExist.lean lines 75–285, 432–561;
- src/New/OneLift/LiftVolumeHeight.lean lines 685–770, 775–857;
- src/New/Determinant/Twist/LongForms.lean lines 1–150, 290–339;
- src/New/Reduction/MainInequality.lean lines 65–197;
- src/New/Reduction/Lattices/Colength.lean opening definitions.
The aggregate denominatorBudget already occurs in sum_clearingBound_add_padicValNat_le and exists_isRegularFamily. HasDenominatorsLe is used for both rank-r projection and rank-one main-pair lines. The latter uses denominatorLe_span_trivialLift and has source rank Unit. Consequently the previous large-rank refinement cannot simply be substituted for the shared budget; in the worst rank-one, full-gap case it gives no saving. The determinant compression height depends on a denominator budget and the main-pair height separately. No downstream Lean reproof performed.

## Uniform local-loss coefficient: exp(180) to 25
Write L=log b, h=r^8, H=h^3, M=p0*p1, B=b+5H, x the prime-sum scale. The source gives r<=3x^5, L^100<=x, x^1000<=x1, x1^100<=b, M<=b^22 and L>=56. Thus x>=2, b>=x^100000 and L<=x. Since 10*3^48<2^81<=x^81,
10 h^6 L <= 10*3^48*x^241 <= x^322 <= b.
In particular B<=2b. The product/factorial upper bound already used by sum_defectBound_mul_log_le gives
b log M + log((2b)! B^(10h^6))
<=22bL+(2b+b/L)(L+1)
<=24bL+4b<=25bL.
Use log 2<1. All quantities positive. Therefore for every finite set of primes T,
sum_{ell in T} localDefectBound D ell * log ell <= 10^8*f*(m/k)*b*L.
This replaces the coefficient exp(180) inside 4*10^6*exp(180)*f*(m/k)*b*L in the source bound. It is an elementary analytic refinement of that existing upper bound, not a measured change in true losses.

## Aggregate budget including rank-one class charge
Let Q=denominatorBudget=f*x*b*L^3/(m*k). The local bound divided by Q is <=10^8*m^2/(x L^2)<=4*10^8/L^2. The preceding source-specific minimum-scale argument gives log L>=3696400, hence L>=10^6.
Retain the source aggregate estimates for the other terms: (1+2t)x^999+x^4000+log G+x^30. From isNegligible_twistError applied to the finite prime support of G and U=(4f+3)r>=1, log G<=x^999. Also t=5r<=15x^5. The other terms are therefore <=2x^4000 (since 33x^1004<=x^4000 for x>=2). As f>=1, L>=1, m<=2sqrt(x) and k<=r<=3x^5, Q>=b/(6x^5)>=x^99995/6. The other-terms ratio is <=12*x^(-95995). Both ratios are <=1/2500, using L>=10^6 and 12*2500<2^16. Hence the total finite-prime aggregate bound including the U(1) class-number charge is <=Q/1250<Q/1000.
This is a conservative source-conditional upper bound, not an evaluated ratio for an actual marked instance. It does not automatically reduce mainPairHeightBound or all other occurrences of denominatorBudget; a parameterized regular-family and lift-height proof is still required. The actual local valuations and norm witnesses remain unknown.

## Completion-aware final inequality
Use the original source's A/B inputs and Theorem C with completion cost explicit (integral_forms_long_with_completion_cost and mul_completion_cost_le). Write d=targetDim>0, n>=alpha*d independent forms with n<=d, alpha=1-4/b^2, E=f*a*L^4>0, H0=mainAmount>=0, R=m*totalRemainder. The source supplies c<=n(H0-R+E), delta<=10*d*log(1+2b^2)*E/L, and
d*(H0-E-b)<=c+2delta+(d-n)*(2x1^2*b^2+b).
Completion cost <=d*b. Eliminating H0 via (n-d)H0<=0 gives
R <= E + (d/n)*(E+2b+20*log(1+2b^2)*E/L).
As log(1+2b^2)<=2L+log 3<2L+11/10 (the degree-5 positive Taylor sum for exp(11/10)>3 is checked exactly), b/E<=1/L^4, and b=exp L>=L^2 for L>=56,
R/E <= 1+(41+22/L+2/L^4)/(1-4/L^4)
<= 42+23/L <43.
The penultimate inequality follows by multiplying positive denominators: difference of the right and left numerators is 1/L-(166+92/L)/L^4>=0 for L>=56. This directly replaces the source intermediate constant 56 in star_inequality by 42+23/log b, under the unchanged A/B/C hypotheses. It uses no proposed smaller denominatorBudget and no high-rank assumption. The final source conclusion R<=E*L still holds; this is a tighter intermediate bound, not an independent verification of A/B/C. No comparison to the historical 1048.26974 benchmark is implied.

## Executed regression
Run node verify.cjs and compare parsed JSON to summary.json. 3000000 distinct finite rational coverage profiles: L=56..3055, j=1..1000, u=4j/(1000 L^4). Exact BigInt tests of positive coverage 1-u, refined rational inequality and constant below 43; 3000000 strict inequalities, 9000006 recorded assertions including six setup/range checks. These are surrogate profiles and not admissible source instances. Cumulative recorded assertions 15731254+9000006=24731260; repeated finite checks are not independent theorems or proof progress. Summary contains selected per-group checksums, not all individual records; deterministic indexed loops reproduce the full domain. Executed in JS before upload, no CI or Lean run.

## Remaining obligations
Need to parameterize IsDenominatorBound / regular-family construction, then propagate the smaller aggregate budget through the actual main-pair and lift-height proof with all constants explicit. Source admissible D, authentic marked operator correspondence, original benchmark 1048.26974 vs 2, independent theorem verification and Lean axiom audit remain unresolved. No certification gate change, deployment, or main-branch merge.
