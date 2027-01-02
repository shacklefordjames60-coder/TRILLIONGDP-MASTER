# JMS-GRH-17000000 — Checkpoints 6000001–10000000
JShackleford project attribution | 2027-01-02 | NOT_CERTIFIED
Continuation from checkpoint 6000000. This is a source-conditional mathematical height-budget analysis and exact finite scalar regression, not a new independent proof of RH/GRH.

## Source audit
Pinned upstream leanprover-community/riemann-hypothesis commit 7debf309b516d638efd26ab3da8f8975bae00ac5:
- src/New/OneLift/HeckeValues/AlgebraicPartSize.lean, lines 477–535: log_norm_map_integralAlgebraicPart_div_le, heightLe_norm_trivialLift_sq. The intermediate bound x^33+8f is absorbed into denominatorBudget for the untwisted squared norm.
- src/New/OneLift/HeckeValues/TwistedValueHeights.lean, lines 305–478, 515–end: mainPairHeightBound, heightLe_inner_starProjection_trivialLift, four-factor main-pair proof, heightLe_inv_heckeValueProd_div_of_mainPair.
- src/New/OneLift/LiftVolumeHeight.lean, lines 775–857: height of compression determinant and combined lift determinant.
- src/New/Determinant/Twist/LongForms.lean, lines 210–290: chain product and completion.
- src/New/Reduction/Data/Sizes.lean opening size table.
Earlier phase inspected FitTwistsExist.lean and MainInequality.lean. Source text read, not compiled.

## Two distinct denominator charges
Let L=log b, Q=f*x*b*L^3/(m*k), E=f*x*b*L^4=m*k*L*Q, C=f*m*b/k+3*x^34, A=f*m*b*L^2, D0=directionAmount and H0=m*k*D0. The original main pair height bound is 2Q+2C+2x1-D0. One Q arises from the untwisted norm, another from the rank-one projection. The former is not the aggregate clearing estimate. The source proof of log_norm_map_integralAlgebraicPart_div_le uses x^33+8f before absorbing it into Q. Retaining U0=x^33+8f there and taking Q'=Q/1250 from the preceding phase for the uniform projection allowance (including the rank-one class charge) gives the proposed main-pair bound U0+Q'+2C+2x1-D0. This needs a proof variant, not replacement of every occurrence of Q by Q'. Keep both conjugate test forms, full pairing integrality, and the original ramified ratio terms.
The source's Hecke product factorization has k/2 main pairs and 5m ramified pairs, with all ratios squared. Thus the total inverse Hecke product allowance is k times the main-pair bound plus 10m*x1. The compression determinant contributes d*(3A+rQ'), with d=targetDim. Adding, the proposed per-dimension lift bound is
3A+rQ'+k*(U0+Q'+2C+2x1-D0)+10m*x1.

## Explicit scalar domination
Retain the source size assumptions x>=2, L>=10^6 (earlier scale analysis), r<=3*x^5, k<=r<=2k, m<=2sqrt(x), f<=x^12, x1>=x^1000, b>=x1^100, f>=1. Also m/k<=4/x^(9/2)<=1, using r>=x^5 and k>=r/2. Q>=b/(6*x^5). Then
3A/(kQ)=3*m^2/(xL)<=12/L;
U0/Q<=6*x^(-99962)+48*x^(-99983)<10^(-6);
C/Q<=4/L^3+18*x^(-99961)<10^(-6);
x1/Q<=6*x^(-98995)<10^(-6).
The normalized positive cost (add kD0, divide by kQ) is at most
12/10^6 + 3/1250 + (1+2+2+10)/10^6 = 2427/10^6 < 1/400.
Therefore, conditional on replaying the smaller projection and untwisted-norm height proofs, the single-lift height is <=d*k*(Q/400-D0). Summing over m lifts costs at most d*(E/(400L)-H0), plus the original chain scalar cost d*b.
Separately, without modifying the existing projection or norm bounds, use the source's original 2Q main-pair charge and rQ compression charge. The normalized positive cost is <=4+12/L+14/10^6<5. This gives a single-lift bound d*k*(5Q-D0) from the existing height inputs and scalar inequalities. Chain height <=d*(5E/L+b-H0). Neither result is Lean-checked here. A source-level replay should parameterize the height lemmas or pass the sharper bounds directly rather than globally change denominatorBudget.

## Completion-aware comparison
With the unchanged A/B hypotheses and the C product-formula argument, let n independent forms cover fraction >=1-4/b^2 of d; c<=n*(H0-R+E), delta<=10*d*log(1+2b^2)*E/L, R=m*totalRemainder, H0>=0. If the chain height bound is d*(aE/L+b-H0), where a=5 for the original height inputs or a=1/400 for the proposed refined inputs, completion costs <=d*b. Then
R/E <=1+(40+(22+a)/L+2/L^4)/(1-4/L^4),
using log(1+2b^2)<=2L+11/10, b/E<=1/L^4, and b>=L^2. For L>=56 the original-height version is <=41+28/L, and the proposed version is <=41+23/L. For the former, the positive cross-multiplied difference is 1/L-(162+112/L)/L^4; for the latter it is (399/400)/L-(162+92/L)/L^4. Both are positive. These improve the sufficient scalar coefficient 56, not the historical 1048.26974 benchmark. The dominant index charge contributes 40 to the limit of 41; further reductions require improving actual size/index estimates or a different comparison argument, not just making Q' smaller.

## Executed regression
Run node verify.cjs and compare parsed JSON to summary.json. 4000000 finite rational coverage profiles L=56..4055, j=1..1000, coverage loss 4j/(1000 L^4). The small L values are scalar surrogate tests, not admissible source scales or actual arithmetic instances. Four exact BigInt assertions per profile (positive coverage, both comparison inequalities, proposed coefficient below 42); seven setup/range assertions. 16000007 recorded assertions, all passed; both comparisons strict on every tested profile. Cumulative recorded assertions 24731260+16000007=40731267. Counts overlap and do not measure proof completion. Summary stores sampled group checksums and deterministic range encoding; full results reproduced by indexed loops, not individually stored. Executed in JS before upload, no independent CI or Lean run.

## Remaining obligations
No source-admissible marked D, actual chosen-place data, complete operator correspondence or historical benchmark reproduction. No Lean replay, axiom audit, independent RH/GRH proof, certification gate change, deployment or merge to main. Next target: the index cost in indexLe_normalizedPoincare and the coverage/translate budget in enough_forms, and formal replay of the separated height bounds.
