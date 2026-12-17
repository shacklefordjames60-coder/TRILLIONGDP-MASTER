# JShackleford CMIE: joint incoming and outgoing slack in a two-edge block

The [four-edge certificate](JS-HECKE-RANK-THREE-FOUR-STEP-MEMORY.md) remembers only the preceding x bin. This reduction instead preserves two separate predecessor statistics on an internal edge: u = 2a + e and z = 2t + Pa + 2Pe. Both are evaluated on the same predecessor tuple.

The [incoming lower bound](JS-HECKE-RANK-THREE-INCOMING-SLACK.md) gives
```
d_in ≥ max(0, ceil(n/P² + x − L0 + u_prev/P)).
```
Separately, the positive one-predecessor truncation of the [outgoing margin](JS-HECKE-RANK-THREE-DISCOUNTED-EDGE-MARGIN.md) permits subtracting z_prev/P² from the outgoing dimension cap. These two corrections bound separate factors in D + 1 − P² d_out − d_in, so both may be used. The bounds are nondecreasing in u_prev and z_prev respectively before subtracting; clipping the resulting dimension at zero preserves the direction of the upper bound.

Partition the source tuples on edge i→j by any disjoint boxes in (u,z), with coordinatewise lower endpoints (u_c,z_c). Denote by A_c(i,j) the sum of upper weights on this subset, ignoring inter-block predecessor information except for the existing zero-history incoming lower bound. Let M_c(j,k) be the one-edge transfer on j→k with both incoming and outgoing corrections from the lower endpoints of class c. Then use
```
B(i,k) = sum_j sum_c A_c(i,j) M_c(j,k).
```
For each actual first-edge tuple, its class supplies safe lower endpoints for the two predecessor statistics. The transfer still groups x in bins, using lower endpoints or extrema in the directions needed for upper bounds; it does not enforce exact equality of x across the two factors, which can only enlarge the count. Thus each exact product is bounded by the corresponding term in the expanded sum. For even m the cyclic estimate is trace(B^(m/2)) with any chosen common upward-rounding scale removed. This does not require enlarging the matrix used for powering. For fixed (x,a), each u or z interval restricts e to an integer interval; intersect those intervals with the edge caps and sum the clipped minimum of the two affine weights by splitting at the crossing. At fixed a and an x bin, t=x−Pa can be bounded by its endpoint values to give conservative class-specific upper sums, or retained exactly. In the binned version, if ranges for e overlap between classes after using endpoint bounds, each A_c must still bound only its stated class; overlap in the relaxed sums enlarges the certificate and can erase the numerical gain.

At the unrounded, exactly partitioned level, every refined class has lower endpoints at least those of its parent. Because first-edge weights are additive over the partition and second-edge weights decrease with both endpoints, subdivision cannot worsen that certificate under these conditions. This comparison need not hold when independently loosening the first-edge bin bounds or rounding every class separately. Round once after summing the block where feasible.

In 1,080 exact synthetic comparisons, summation grouped by the two predecessor statistics matched direct two-edge enumeration at singleton precision, and the coarser class bounds fell between the singleton result and the zero-history certificate. These tests verify the bookkeeping only. The small-prime rank-three instance P=5, N=400 still has the previously computed certificate 4310.571734… against target 2; no improved numerical certificate is claimed here.

**Next mode of attack:** evaluate this coupled transfer on that small-prime instance and compare it against the four-edge certificate at equal grid resolution. The uniform Hecke bound, a fresh Lean replay, and an independent RH proof remain open.
