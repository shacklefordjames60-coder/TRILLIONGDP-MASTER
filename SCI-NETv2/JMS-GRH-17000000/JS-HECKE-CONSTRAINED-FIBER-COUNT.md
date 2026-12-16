# JShackleford CMIE: count boundary errors inside constrained fibers

The [positive-trace error bound](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/f7f847cf43d9411c66304c55e2a83218b8345857/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-POSITIVE-TRACE-ROUNDING-ERROR.md) compares with the universe of all exponents, losing the constraints already known. We can eliminate one coordinate while preserving every other inequality exactly and factor several eliminations when their root neighborhoods do not overlap.

## Fiber sign lemma

Fix a root b and letter j and all coordinates except the adjacent pair at that root in letter j. Fix the pair sum. Increase the distinguished coordinate of the pair by u and decrease the other by u. For any defect D_(l,i), put W=P^((j−i) mod N)/(q−1). Differentiation of the displayed defect formula in the carry checkpoint gives:
- At root l=b the slope is 2W+1_(i=j)>0.
- At an adjacent root l=b±1 it is −W, with an additional −1 only if i=j and the neighbor's distinguished row is the decreased coordinate.
- At all other roots the slope is zero.

Indeed the signed difference e at letter j changes by +2 at b and −1 at either existing neighbor for either parity. The special coordinate term only changes for i=j. At b it increases; at a neighbor it can only decrease. No integrality is needed for the slope statement.

Consequently the exact inequalities in the target root are upper endpoints on the fiber, the neighboring constraints are lower endpoints, and the remaining roots only accept or reject the entire fiber. Intersect with the nonnegative interval for the pair. If integer endpoints are L≤U, the exact contribution is U−L+1, or zero if the interval is empty. For strict inequalities use the exact open endpoint before rounding. This counts over fixed data already subject to the unchanged roots, not over all arrays.

## Local own-letter rounding and multiple fibers

Relax just D_(b,j)≤H to D_(b,j)<H+1, holding all other ceilings fixed. Its slope 1+2/(q−1)>1 implies that at most one new integer is admitted, including when the old interval is empty. The endpoint from every other constraint is still enforced. On fibers with at least M≥1 old points, the relative increase is at most 1/M; therefore only thin and empty fibers need a separate estimate. This does not assert the same one-point bound for relaxing other letters of the same root, where the slope can be smaller than one.

Choose roots at pairwise distance at least three, and at each choose one letter. The pairs of row variables are disjoint, and the affected root neighborhoods are disjoint. Conditional on all fixed coordinates and the chosen pair sums, each local interval is independent of the other fiber variables; the exact count on this subfiber is the product of the interval lengths in integer points. For own-letter relaxations on s such roots, when each interval initially has at least M points, the conditional multiplicative loss is at most (1+1/M)^s. Thin/empty subfibers are not covered by that bound.

**Verification.** Checked 63,840 exact scaled slope signs over both parities and several ranks/cycle lengths. The formulas prove the signs in general. This gives constrained slicing and identifies the next proof question: bound the mass of the thin/empty fibers in the remaining coordinates instead of using the full binomial universe. It does not yet do so uniformly, prove the genuine combined Hecke bound, or yield an independent RH proof.
