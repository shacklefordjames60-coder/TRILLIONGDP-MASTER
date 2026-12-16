# JShackleford CMIE: positive transfer majorant with a rounding-error bound

Dropping flags from the [exact reflected trace](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/121aef37b280776e763d21915f8523856eca27ed/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-REFLECTED-PAIR-TRACE.md) gives a nonnegative matrix, but not the exact count. Here is an explicit error bound and why it does not yet close the proof.

Let V=binomial(n+k−1,k−1), B=binomial(n+k−2,k−2)V^(N−1). Assume q−1>2n. Let E be the number of arrays satisfying the exact defect cutoffs H_b. Let F count arrays satisfying the floor cutoff v_i+floor(C_i)≤H_b at every root and letter. Finally let T be the trace count using all digit classes, unadjusted cutoff H, and no flags or signs. Take the carry state range large enough to include both floor(C_i) and, when integral, C_i−1 (enlarging the prior lower endpoint by one is safe). Then
```
E <= F <= T,
F−E <= N(k−1) B,
T−F <= (2^(k−1)−1)(k−1) B.
```

## Proof

A canonical floor path is unique. If an array contributes to F but not E, it has some root b and letter i whose exact defect lies strictly between H_b and H_b+1. Fix all the other letters and the other k−2 entries in letter i. The pair at b,b+1 has fixed sum, so vary the distinguished entry v by one, decreasing its partner by one. Then e_i=v_i−w_i increases by two and the exact defect has step 1+2/(q−1)>1. At most one integer choice gives the bad open interval. There are binomial(n+k−2,k−2) choices of the fixed entries (their sum is at most n). This gives B per selected root-letter and hence the first error bound.

Every closed digit path has residuals in [0,1]. The only noncanonical choice is the all-maximal path, and it exists only when C_i is integral. Integrality at one letter implies integrality at all because P C_(i+1)=C_i+e_i and the cycle can be followed backwards. For each root, fix letter i=0. Varying the distinguished entry at that letter as above changes C_0 with step 2/(q−1); its total available range has width ≤2n/(q−1)<1. Thus at most one assignment yields integrality, giving B arrays per root. An array has at most two paths per root, and if any noncanonical path contributes there are at most 2^(k−1)−1 contributions beyond the possible canonical one. The union bound proves the second error estimate. A state truncation that retains every canonical path can only improve the same upper bound.

## Qualification

Since B/V^N=(k−1)/(n+k−1), the counts differ by O_(N,k)(V^N/n) in absolute normalized units. But the proof ultimately multiplies the count by the flag index, which can grow rapidly with q. An error small relative to all arrays is not necessarily small relative to the sparse admissible set. Therefore a bound uniform in q does not follow. The better target is to bound the exceptional slices *within the other root constraints*, or work directly with the exact signed trace. The floor sandwich was checked on 1,506 arrays (118 floor-only arrays); the two union bounds above are proved by the slicing argument. No combined arithmetic Hecke bound or independent RH proof is established here.
