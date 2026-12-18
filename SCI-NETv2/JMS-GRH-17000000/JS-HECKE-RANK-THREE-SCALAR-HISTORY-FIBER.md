# JShackleford CMIE: one scalar for two predecessor constraints

The [joint-slack block](JS-HECKE-RANK-THREE-JOINT-SLACK-BLOCK.md) uses predecessor statistics u=2a+e and z=2t+Pa+2Pe, in addition to x=t+Pa. For a fixed exact pair (x,u), every source tuple with 0≤a≤K, t,e≥0 and t+Pe≤n is parameterized by an integer a, with t=x−Pa, e=u−2a. Thus its fiber is exactly the following interval:
```
A = max(0, ceil((x+Pu−n)/(3P))),
B = min(K, floor(x/P), floor(u/2)),
A ≤ a ≤ B.
```
An interval with A>B contributes zero. Arbitrary extra constraints on the actual Hecke model may shrink the interval; the interval above still contains every admissible tuple.

On the fiber,
```
z = 2x+2Pu−5Pa,
D = n−x+4Pa−Pu.
```
In particular, z_min=2x+2Pu−5PB and D_max=n−x+4PB−Pu occur at the same endpoint B. For an internal edge of a two-edge block, retaining (x,u) of its predecessor therefore preserves the incoming correction exactly and gives a valid nonnegative predecessor z lower bound without storing a second independent statistic. It is not exact for the outgoing constraint on all predecessor tuples.

For each fixed exact (x,u), next x value y and preceding history lower bounds, the **local relaxed source mass** can also be summed over the entire a interval without replacing D by D_max at every term. Indeed the two dimension caps before clipping have slopes 4P and 5P, respectively: the first cap is D+1−d_in_lower and the second is 1+P²(L0−y)−z−history_lower−d_in_lower. Their floors retain these slopes because a and P are integers. The resulting max(0,min(cap1,cap2)) is a piecewise arithmetic progression; split at the two zero crossings and the mutual crossing, then sum each segment. No enumeration in a is needed. To use this with the earlier bin rounding, the resulting per-bin sums still must be enclosed with a valid upward bound; exact fibers are not a license to evaluate only a representative (x,u) of a bin.

The interval, cardinality, and endpoint extrema matched direct enumeration on 14,487 exact fiber cases (10,944 tuples) for P in {3,5,7}, n in {12,23,39}, K in {1,3,5}. This is an algebraic and implementation check, not a computation of the P=5,N=400 bound. The last computed certificate for that case remains 4310.571734… against 2.

Next mode of attack: bound the sum over (x,u) bins and compare its numerical enclosure against the four-edge certificate on the same grid. No independent RH proof or Lean replay.
