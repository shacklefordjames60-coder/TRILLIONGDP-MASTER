# JShackleford CMIE: a cyclic transfer bound for every neighboring constraint

The [alternating-pair bound](JS-HECKE-RANK-THREE-ALTERNATING-PAIR-BOUND.md) retained only alternate instances of x_k+x_j/P²+2e_j/P≤L0. This calculation keeps that inequality around the whole cycle, by a positive transfer matrix. It still drops some information from the stronger edge constraints and still misses the target.

For x=t+Pa, the number of nonnegative (t,a) with that x is floor(x/P)+1. Relax a≤K, but use its dimension-factor upper bound PK+n−Pe+1. Write F(E)=sum_{0≤e≤E}(PK+n−Pe+1), and set F(E)=0 for E<0. The adjacent variables x,y restrict the depth on their edge to
```
E(x,y) = min(T, floor(P(L0−y−x/P²)/2)).
```
After relaxing the remaining constraints, the total mass of labeled cyclic sequences of length m=N/2 is bounded by the trace of the m-th power of the nonnegative matrix with entries (floor(y/P)+1)F(E(x,y)), indexed by 0≤x,y≤floor(L0). Indeed, expanding the trace enumerates ordered cycles, and each edge depth can be summed independently at fixed x,y.

For a smaller rigorous upper bound computation, partition the integer x domain into intervals with lower endpoints l_i. F(E) is nonincreasing in both arguments. Replace the edge weight on each rectangle by F(E(l_i,l_j)), and sum exact multiplicities over the target interval j. This gives the reduced matrix B_ij=F(E(l_i,l_j))·[H(max_j)−H(l_j−1)], where H counts all (t,a) with x≤its argument. Every term is nonnegative, so the true relaxed cyclic mass is no greater than tr(B^m). Further round each entry upward in units of C/10^9, where C is the earlier one-neighbor sum, and use exact integer matrix powering before scaling the trace back. Neither grouping nor rounding can make the bound too small.

At P=5, N=400, n=5^100, 64 nearly equal intervals and exact integer arithmetic give
```
0.000967 ≤ rounded cyclic bound / C^200 < 0.000968.
```
The preceding alternating-pair bound was between 0.055744 and 0.055745 of C^200, so the cyclic bound is over 57 times smaller than that bound, but its normalized value is still greater than 2. This is neither a counterexample to the operator inequality nor a bound for other ranks.

**Next mode of attack:** use the stronger state with separate t and a and enforce the edge-capacity constraint from both ends. Refining just these bins cannot recover the information we deliberately discarded. No independent RH proof or Lean replay.
