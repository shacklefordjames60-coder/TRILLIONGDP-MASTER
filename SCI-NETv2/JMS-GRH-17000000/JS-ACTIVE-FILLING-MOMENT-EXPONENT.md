# JShackleford / Miles — active filling-moment exponent
2026-12-27 07:00 ET. Source-dependent symbolic refinement of a proposed construction; not a new formal replay or independent RH proof.

Sources at pinned lsernau/grh-lean commit 72fead102f663d5c7a407964a13dc0cf9d977207:
- grh/src/New/Spanning/Unfolding/Setup.lean (IsAdmissible)
- grh/src/New/Spanning/Unfolding/SquareExpansion.lean (secondMoment_compl_besselS_le)
- grh/src/New/Spanning/RemainingTerms/Sum.lean (pow_mul_mainSecondMoment_div_le)
- grh/src/New/Spanning/Unfolding/FillingAdmissible.lean (exact ratio expansion).
Predecessor c3acfc92fdaeb8d4e351801410ff370ba9212262.

## Active inequalities, rather than numerical padding
Put h=kf (source h>=40), b>=1000, tau^4=b^h, M>=b^19, and let R=D_main/D_id. The source assumes R<=(M/b^6)^h. Search of the named hypothesis located two direct consumers (the similarly named MomentBounds lemma is not an invocation of this hypothesis).

1. SquareExpansion uses meetBound >= (M/b)^f. The link contribution relative to D_id is bounded by (b^3/M)^h R. To retain the existing b^-30 link bound, a replacement R<=(M/b^c)^h suffices if (c-3)h>=30. For c=19/4, this is automatic (7h>=120); the final square-root and triangle estimates remain unchanged.

2. RemainingTerms/Sum: set x=tau(2/M)^h<=1. For i>=1 and l<=i+1, the term relative to D_id is <=tau^7 x^i R<=tau^8 (2/b^c)^h. The required endpoint is tau^-10. Equivalently 2^h<=b^((c-9/2)h). For c=19/4 this is just 16<=b, well below the source assumption b>=1000. Raising to the fourth power makes the comparison integral. The existing tail bound, and hence the subsequent sum using it, can be retained. This is a new proof of that local implication, rather than merely replacing a constant in an existing lemma. The weakest exponent furnished by this bound alone is c>=9/2+log_b(2); at i=1,l=2 and saturating R this is the exact requirement. The link condition is weaker here. The precise source implementation still needs the modified admissibility hypothesis and both local proofs replayed.

## Level target and propagation
As in the 06:30 checkpoint, the actual support bound gives log[d_B((k-1)!)^f]/(hB)<0.000261, B=log b, and the retained moment error is <=0.000002 hB. Replacing the level target shift by c_target=4.7503 preserves the new upper ratio exponent 4.75, since 0.000261+0.000002<0.0003. The lower bound is still above 11hB using log M>=19B. The same level prime window argument works after reselecting N; it is not a claim about changing an already selected witness. The previous argument's per-a-place excess coefficient changes from 28.001301 to 26.751301. Keep the other terms in the preceding envelope unchanged:
K=26.751301/3840+2e-9,
[(K+0.00000161+(64/15)*A)/B+140/B^(5/3)+(19.72+0.031282+26*A)/B^2]/(1-4/B^2), A=21/10^8.
For B>=10^12, endpoint about 6.970393e-15 (conservative rounded upper 6.971e-15); roughly 4.46% below the preceding conditional bound. This is secondary and does not change the separate reconstructed benchmark 1048.26974 vs 2.

Validation: 3,375 exact integer comparisons (b in {16,17,1000,4096,10000}, h=40..64, i=1..5 and l=0..i+1) for the tail fourth-power comparison, link exponent and index inequality. The arbitrary-h and arbitrary-index arguments above are symbolic, not inferred from fixtures. Neither a fresh Lean replay nor actual exceptional-prime Hecke pairing has been produced. Reuse: isolate active slack budgets before choosing an approximation/level in a moment certificate. Do not repeat shaving the source exponent: it cannot settle the independent 1048.26974 benchmark. Next mode of attack: derive a genuinely independent constraint for the weighted principal-level pairing, preferably a determinantal or exact rank obstruction that can be evaluated without enumerating all edges. Identify the data needed to instantiate it.
