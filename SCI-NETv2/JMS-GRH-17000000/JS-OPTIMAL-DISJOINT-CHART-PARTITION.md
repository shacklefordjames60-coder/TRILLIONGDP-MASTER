# JS — exact optimum for disjoint orientation charts and rank-range cutoff

Dec 28 09:00 ET. Extends 7e3061a8ac23d66d8e7d6df23677e633694d9d22 (disjoint opposite-orientation charts). Source-dependent optimization theorem for that chart family, not arbitrary interpolation or an independent RH proof. No actual new principal-level matrix or Lean replay. Separate reconstructed benchmark remains 1048.26974 vs 2.

Pinned source lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207, Depth.lean and ElementaryDivisorTheorem.lean, as in preceding checkpoint. Let r<=b=k-r and P>=2. A component with a first-block rows and d second-block columns, h=min(a,d), has cost
 C(a,d)=2h/P+|a-d|/P^(2h).
All component sizes positive and sums of block sizes fixed. The previous construction yields D_partition=Nn/(2k) sum C. We now solve the optimization over ALL such disjoint component partitions, not just two-component examples.

## 1. Merge lemma and exact global optimum within the family

If two components have the same orientation (a_i<=d_i for both, or a_i>=d_i for both), then h_merge=h_1+h_2, excess_merge=e_1+e_2, e_i=|a_i-d_i|. Thus
 C(a_1+a_2,d_1+d_2)=2(h_1+h_2)/P+(e_1+e_2)/P^(2(h_1+h_2))
 <= C(a_1,d_1)+C(a_2,d_2).
The inequality is strict whenever either excess is positive. Balanced components can merge into either orientation with no increase. The merged component has the same source interpolation construction and its own matching-plus-dense chart; it does not require preserving the previous edges or order product.

Iteratively merge components of each orientation. If all are column-heavy or balanced, one component suffices. If some are genuinely row-heavy and some column-heavy, an optimum with exactly two components exists. Because b>=r, there cannot be only row-heavy components without all balanced. The two strict opposite orientations have the unique size description (r-s,t),(s,b-t), with s,t>=1 and s+t<r. Hence the exact family optimum is
 C_opt=min(2r/P+(b-r)/P^(2r), min_(s,t>=1,s+t<r) [2(s+t)/P+(r-s-t)/P^(2t)+(b-s-t)/P^(2s)]).
No partition with >=3 components can improve it. This theorem resolves the partition search; it does not assert optimality among all chart types.

For fixed h=s+t, b>=r implies s>=t can be chosen: swapping s<t improves or preserves the cost, with difference (b-r)(P^(-2s)-P^(-2t)). Moving one from t to s when t>=2 improves iff
 (b-h)/(r-h) > P^(2(s-t+1)).
This follows by comparing the exact adjacent geometric terms, and gives a discrete convex split rule. For r=18 at most 136 candidate pairs, or fewer under s>=t. No need to enumerate arbitrary component partitions.

## 2. Exact rank-range obstruction for THIS family

Let B=b-r>=0. For each pair h=s+t<r:
 C_pair-C0 = -(r-h)(2/P-P^(-2s)-P^(-2t)) + B(P^(-2s)-P^(-2r)).
The first quantity in parentheses is positive and the second coefficient is positive. Thus a strict improvement occurs exactly when
 B < B_*(s,t) = (r-h)(2/P-P^(-2s)-P^(-2t))/(P^(-2s)-P^(-2r)).
Let B_max=max B_*. If B>=B_max, the original single chart is optimal among every disjoint partition in this family. This provides an exact ceiling on where the new mode of attack helps, not a universal assertion on the genuine operator.

For the pinned candidate r=18,P=535919, exact BigInt cross multiplication over all 136 possibilities finds the maximum at s=16,t=1:
 B_max=(2/P-P^(-32)-P^(-2))/(P^(-32)-P^(-36)) ~=8.00024666056281 * 10^177.
This is a threshold for B=b-r=k-2r, not the value of any actual source parameter. For arbitrary r>=3, there is at least one improving pair at B=0, but above the exact cutoff none. Use the min from section 1 for the actual rank; do NOT extrapolate the balanced nearly-ninefold factor. At the cutoff, refining partitions cannot help; a different interpolation witness is needed for still smaller endpoint loss.

## 3. Validation and next step

680 exact dynamic-program optima over all component partitions for P=2,3,5,11, 2<=b<=18 and 1<=r<=b; all equal the one/two-component formula, 510 strictly improve the original chart in these finite examples. 15,504 exact two-component split comparisons and 136 exact candidate B_* comparisons. The merge proof and affine threshold are symbolic, not synthetic estimates of real rank. Complexity: O(r²) comparisons of symbolic powers/rational terms, independent of actual monomial dimension or astronomical b enumeration. Source-dependent endpoint bound stays l <= (Nn C_opt/(2k)+c2+delta m)M0; no measured benchmark change.

Next mode: inspect actual global exceptional-prime inequality for the rank-dependent factor k and quantify which ranks can use this construction. Avoid more partition enumeration now that the family optimum is established. The genuine principal-level weighted pairing and full independent proof remain unverified.
