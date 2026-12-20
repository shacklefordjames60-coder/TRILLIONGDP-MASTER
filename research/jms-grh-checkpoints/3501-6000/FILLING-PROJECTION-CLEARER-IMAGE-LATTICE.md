# Native comparison: exact projection-clearer criterion in fixed local lattices

The [pinned source compression bound](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/OneLift/LiftVolumeHeight.lean#L662-L716) obtains a local determinant bound from a map Lambda that makes projected integral inputs integral, after excluding false lifts. The witness is about a specified integral input module with a specified arithmetic pairing, not about complex moments.

Here is a symbolic criterion for a finite-rank lattice presentation of that witness. Work over a DVR O with fraction field K, normalized valuation v, and integral lift coordinates O^d. At a split pair use the two bases in their fixed arithmetic normalization. Let G be their invertible mixed Gram matrix, in the convention Gc=h(y) for the projection coordinates c of y, where h collects the pairings with the test basis. Let Y be exactly the permitted integral inputs. Suppose the image h(Y) has full-rank lattice F O^d for an invertible F over K. Then:
```
pr(Y) = S O^d,   S = G^(-1) F.
Lambda pr(Y) is integral  <=>  Lambda S has entries in O.
```
For arbitrary invertible Lambda over K, the smallest possible v(det Lambda) is v(det G)-v(det F): taking Lambda=S^(-1) attains it, while integrality of Lambda S forces v(det(Lambda S))≥0. Changing an O-basis of the image multiplies det F by a unit, so the cost does not depend on the choice of its generators. This sign convention corresponds to |det Lambda|=q^(-v(det Lambda)) when |pi|=q^(-1). Use the paper's own field/embedding normalization to translate the value into its beta bound.

If the chosen implementation separately requires Lambda to be integral, use Smith exponents s_i of S (after clearing a common denominator if needed). Multiplying by the Smith left basis reduces the condition to divisibility of column i by pi^max(0,-s_i). The minimum determinant valuation in this constrained case is sum_i max(0,-s_i); it need not equal max(0,-sum_i s_i). For example S=diag(pi,pi^(-1)) has unit determinant but still needs one factor of pi for an integral clearer. Rank-one divisibility was cross-checked on 1,200 small integer cases across 2,3,5.

The native source still needs a finite local presentation of the actual lattice Y and pairing image; F is not automatically the identity. Apply separately at each relevant embedding. The criterion itself is not a Lean replay, does not claim the native lattice has already been presented over a DVR, and does not verify any genuine pairing or improve the benchmark.
