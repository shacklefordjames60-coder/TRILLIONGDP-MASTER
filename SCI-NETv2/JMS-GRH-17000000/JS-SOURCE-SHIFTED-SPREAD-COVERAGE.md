# JS-SOURCE-SHIFTED-SPREAD-COVERAGE

2026-12-29 00:00 ET. Follows JS-SOURCE-GLOBAL-REMAINDER-COEFFICIENT (f6383a2342b40dfa0db1acb09660e1e3f0fbe8a6). A source-dependent mathematical refinement of the translate coverage budget, not a Lean replay, finite Hecke-grid improvement or independent RH proof.

Source: leanprover-community/riemann-hypothesis 7debf309b516d638efd26ab3da8f8975bae00ac5, src/New/Reduction/ShortAndEnough.lean (exists_le_finrank_iSup_range_normalizedPoincare, range_normalizedPoincare, indexLe_normalizedPoincare), src/New/Spanning/SecondMoment/FewTranslates.lean. The source calls a spread covering theorem for ramified source restrictions, with a 5d log(1+2b²) cost. Pinned dependency in lake-manifest.json: TauCetiProject/TauCeti 8da081f38942c3b2b4930ac863f772106d6ef9d8, TauCeti/LinearAlgebra/Spreading.lean, definition IsSpread and rank-sum greedy argument. We use the definition directly, not a stronger unverified theorem about actual matrices.

Let n be the full source dimension, r>0 the ramified source dimension, d>0 the target dimension, eta=3/(16b²), c=(n-r)/n<=b^-8, b>=2. (Here r denotes restricted source dimension, not the rank parameter in the earlier global bound.) The source supplies IsSpread at eta. For a target subspace F of missing share delta=1-dim(F)/d, select the translate whose full preimage dimension is <=n(1-delta/2+eta). Intersecting that preimage with the ramified source can only reduce its dimension. Rank-nullity for the restricted map into target/F therefore gives
  gain >= r - n(1-delta/2+eta) = n(delta/2-eta-c).
Set h=2eta+2b^-8=3/(8b²)+2b^-8, tau=4/b². For delta>tau, h<tau and hence
  gain >= n(delta-h)/2 >= r(delta-h)/2.
Thus the shifted missing share, not the unshifted missing share, contracts:
  delta_new-h <= (1-q)(delta-h), q=r/(2d).
The normalized maps have the same ranges as these restricted maps because their scalar factors are nonzero. A translate which makes positive progress is new; if the target is reached earlier, stop.

Take F=0 in the preimage inequality: d>=n(1/2-eta-c). For b>=2, eta+c<=3/64+1/256=13/256, implying r<=n<=256d/115<9d/4. Also b^-8<=b^-2/64, so h<=13/(32b²) and tau-h>=1/b². For b=2 the required initial coverage is zero. For b>2 and 0<q<1, after at most
  ell=ceil(log((1-h)/(tau-h))/q)
steps we have delta<=tau, using 1-q<=exp(-q). Therefore
  ell*r <= 2d log((1-h)/(tau-h))+r <= (4 log b+3)d.
If q>=1, a single greedy step forces delta_new<=h<tau, and its cost r<9d/4 also satisfies the same upper bound. This covers all admissible dimensions without assuming that q is small. The original coverage target (1-4/b²)d is unchanged. The full-source-to-ramified codimension loss is retained rather than dropped.

## Propagate into the preceding global error budget
Write L=log b>=128, E=f a L³, F0=f a L⁴ (F0 is the error scale, not the subspace F above). Keep the source per-translate index upper bound 2rE unchanged. Now the total index divided by d is I_new<=2(4L+3)E rather than I_old=10 log(1+2b²)E. Hence 2 I_new/F0<=16+12/L. Combining the preceding checkpoint's S/F0<=5/L, H/F0<=9/L, alpha>=1-1/L and nonnegative main term:
  mR/F0 <= 5/L+(16+21/L)/(1-1/L)
          =16+5/L+37/(L-1) <=17.
The final inequality holds for L>=128 by cross-multiplication. Relative to preceding explicit coefficient 41, 17 is 58.54% smaller; relative to original coefficient 56, 69.64% smaller. Leading index coefficient 40 becomes 16 in this upper bound. This is an analytic constant refinement, not a reduction in the actual remainder or measured runtime. The upstream final absorption into L already accommodates such constants; no stronger asymptotic exponent is claimed.

Validation: 4096 exact rational cross-multiplications for tau-h>=1/b², 4096 for the dimension ratio r/d<=9/4, 4092 for the shifted gain inequality with admissible synthetic dimensions and missing shares, and 4096 for the final coefficient (L=128..4223); total 16,380, no discrepancies. All are algebraic regression checks, not actual group translates or genuine Hecke rows. They use integer b=2..65; the inequalities above cover admissible real b. No independent Lean compilation.

Next: the original per-translate index proof pays 2rE via n<=2r. Its actual colength witness is n*allowedLoss(l). Retain nE per translate rather than 2rE using c<=b^-8; inspect the downstream index chain and determine whether a rank-selected family can do better than nE without new arithmetic assumptions. A reusable consequence here is the shifted residual rank-covering argument for bounded additive loss, avoiding matrix enumeration under the verified spread hypothesis. No independent verification of that hypothesis on our own genuine Hecke data has been established. Reconstructed finite benchmark remains 1048.26974 versus target 2.