# JShackleford CMIE: use the remaining degree, not merely a feasible degree

The [stratified transfer](JS-HECKE-RANK-THREE-STRATIFIED-TRANSFER.md) used the outgoing edge condition only to discard impossible depths. The very same lower bound on the required edge power also gives a smaller **dimension** for the surviving degrees, with no extra transfer-state coordinate.

Write x=t+Pa in the source, y in the next slot, e for its depth and D=Pa+n−t−Pe for the source's binary degree. From [the retained corner inequality](JS-HECKE-RANK-THREE-NEIGHBOR-DEPTH-COUPLING.md), before cancellation with D, we have
```
P² d_out ≥ D + P² y + x + t + 2Pe − P² L0.
```
The remaining dimension factor is max(0,D−P²d_out−d_in+1). Ignoring only the incoming contribution d_in and using the lower bound gives, at surviving tuples,
```
dimension factor ≤ min(D+1, 1+P² L0−P² y−x−t−2Pe).
```
Thus the amount of slack in the already-used test reduces the weight. A nonzero tuple still requires P²y+x+t+2Pe≤P²L0.

For each source rectangle and target bin use the same lower bounds on x,t,y as before and the same upper bound g on x−2t. Since the weight is integer, set R=floor(P²L0)−P² y_min−x_min−t_min. Sum min(n+g+1−Pe,1+R−2Pe) over the allowed depths e≤min(floor(R/(2P)),floor((n−t_min)/P)). If R<0 the rectangle contributes zero. Otherwise both affines on this interval are nonnegative; split at Pe=R−n−g and sum each affine with the ordinary integer prefix formula. Count the exact number of source points in the rectangle and use the same upward-rounded cyclic trace.

At P=5,N=400,n=5^100, using 64 x bins and 96 a bins (3,136 nonempty rectangles) and upward rounding in units C/10^12, exact matrix powering puts the normalized upper certificate strictly between 36,542 and 36,543. The previous certificate exceeded 3.29·10^15. This is an improvement of more than 90 billion, but it still falls short of proving the bound 2.

**Next mode of attack:** retain the incoming factor and the omitted positive terms in the edge margin. The upper certificate is not a lower bound on the residue space or a proof of the operator estimate. No Lean replay or independent RH proof.
