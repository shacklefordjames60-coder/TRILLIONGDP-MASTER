# JShackleford CMIE: first use of edge history in the small-prime transfer

The [discounted margin recurrence](JS-HECKE-RANK-THREE-DISCOUNTED-EDGE-MARGIN.md) shows that the lower bound used by the [incoming-slack transfer](JS-HECKE-RANK-THREE-INCOMING-SLACK.md) can also retain the preceding slot. Before introducing a larger state, this checkpoint tests one predecessor term on alternating edges.

In the exact margin formula, retaining the unwrapped term r z_(j−1) while dropping the other nonnegative omitted terms is valid when m≥3; the target wrap term is separately nonnegative when written as (P²/w)(a_k+e_k). Since z_(j−1)≥x_(j−1), the outgoing slack upper bound decreases by x_(j−1)/P². The grouped matrix M(u) is the earlier one-step matrix with this extra subtraction using a lower bound u for x_(j−1). It keeps the prior lower bound on the incoming factor and both affine weight caps. In particular the new integer slack intercept is floor(P² L0−u/P²) minus the other integer terms.

Use consecutive two-edge blocks i→j→k around the even-length cycle. On the first edge keep M(0); on the second edge keep M(u_i) where u_i is a lower endpoint for the group containing source bin i. Let
```
B_ik = sum_j M(0)_ij M(u_i)_jk.
```
Then tr(B^(m/2)) bounds the cyclic sum. This follows by grouping each original cycle into two-edge blocks and expanding the trace. If each one-step matrix was rounded up in the same units C/10^12, divide back by (10^12)^m for the normalized trace.

For P=5,N=400,n=5^100, use the same 96 x bins, 128 a bins and 6,240 nonempty rectangles as the incoming-slack checkpoint. Group every 12 consecutive x bins to obtain eight lower endpoints u_i. Exact arithmetic gives a normalized certificate between 4716.108735 and 4716.108736, compared with between 5644.199451 and 5644.199452 on the same grid without predecessor memory. That is a roughly 16% reduction, not the target 2.

**Next mode of attack:** include the predecessor contribution to the incoming power as well, or use a weighted transfer inequality that incorporates this history at every edge without a large matrix. No Lean replay or independent RH proof.
