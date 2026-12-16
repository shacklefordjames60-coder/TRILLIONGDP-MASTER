# JShackleford CMIE: replace the coarse averaging size condition

Dec 16 Eastern. This is a larger sufficient range for the **one local averaging construction**, not for the whole published Hecke theorem. It combines the direct degree and path-weight arguments with the published invariant trace average and pairing hypotheses.

Let N=2ℓ>0, R=P^ℓ, q=R², k≥2, n≥1, and suppose 2n(k−1)R+k≤q. This replaces the older sufficient condition Nnk(ℓ+2)+n+k<R at the two specific points below; no changes to other size hypotheses in the Hecke chain are asserted.

1. The [single-copy degree bound](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/e09dbc17aefcebf287e7a90394f953124b619aac/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-SINGLE-COPY-DEGREE.md) gives D*=n(k−1)S with S=Σ_{d=0}^ℓ P^d<2R. Hence D*+k≤q and D*<q, sufficient for the invariant trace construction. The required degree restriction applies to each contracted ψ, not to the full tensor product.
2. The [direct signed path bound](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/8eed5b67e3035313bdb09a58a97bbe62f7a438c5/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-SPARSE-TELESCOPING-WEIGHT.md) gives |E−Dcopy|≤2(c−1+L*) for a coefficient surviving modulo w^c, where E=(1−1/q)Δ and 2L*=n(k−1)[1/(R(P−1))+S/(qR)]. As 2n≤q, the rescaling error is at most 2n/q. The assumed range implies n(k−1)/R≤1/2. Consequently
```
2L*+2n/q ≤ 1/[2(P−1)] + 1/R + 1/[(k−1)R] ≤ 3/2 < 2.
```
Therefore |Δ−Dcopy|≤2c holds throughout this larger range.

By contraction with invariant linear forms, the other copy weights vanish on any surviving support term, so the same error controls the single remaining normalized row weight. The [7c-window argument](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/7899dc06e84d673381ff154f2ec2089e25c91e67/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-THINNER-DEFECT-WINDOW.md) now applies: Δ>7c forces a bad row weight >5c, and bad row weight >5c forces Δ>3c, enough for the halfway pairing. In the pinned insertion proof those two implications and a bound for the degree of ψ are the only places the older size condition enters, through its degree and weight lemmas. The respective replacement bounds supply them; the unchanged invariant trace, coordinate contraction, and all-edge pairing hypotheses are still inputs. Therefore the all-letter average satisfies the same pairing congruence at w^c and the 7c support restriction under this wider sufficient local range.

Exact regression evaluated the new upper integer n=floor((q−k)/(2(k−1)R)) at P=2,3,5,11,535919, ℓ=1,…,10, k=2,3,4,8,17,64. Of these, 259 had n≥1. All 259 satisfied the degree and signed-error inequalities and lay above the old sufficient threshold. The algebra proves the range, not the finite test. No claim that these tuples are actual admissible global Hecke parameters.

**Faster-path decision:** use the larger local size range, roughly n≤P^ℓ/[2(k−1)], to avoid treating the old N-times-ℓ budget as an intrinsic constraint. Next address the invariant-trace or residue-dimension comparison in the actual operator. No Lean run, global arithmetic bound, or independent RH proof.

Primary sources: [invariant averaging size inputs](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/AveragingMap.lean#L512-L624), [trace average hypotheses](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/InvariantAverage.lean#L938-L973).
