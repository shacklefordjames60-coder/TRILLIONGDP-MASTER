# JShackleford CMIE: a whole-sector rank bound for the rank-three obstruction family

This extends the [wide-target certificate](JS-HECKE-WIDE-TARGET-RANK-THREE.md) from a subset of columns to a kernel dimension bound on every full sector used in the [three-digit barrier](JS-HECKE-THREE-DIGIT-NEAR-TOP-BARRIER.md). The total parahoric-normalized contribution of these sectors is less than 2^-89 in the specified admissible case. Other sectors and the global estimate are not covered.

Use the same P=p=2^61−1, N=20, n=P^5, q=P^20, U=floor(n/(64P)), h=486000 and K=h+floor(2n/(P²−1))+1. The degree m_i of the two-row block is in [U,2U] at all even letters; the degree outside the block is in [U,2U] at all odd letters. There are (U+1)^20 such sectors. In particular K≤U.

## Enlarge the probe set by using any one even letter

A target with complement d is forbidden if d_i≤m_i−K at **at least one** even letter i and all odd complements are below P^4. At that even i, the previous defect bound K−2n/(P²−1)>h is unchanged: all other even target exponents can be arbitrary, since the negative even contributions were already bounded by n. This leaves the entire odd probe rectangle available for every such even target.

In a fixed weight block, fix an odd residue tuple modulo P^4. The odd binomial evaluation matrix over the full odd rectangle is invertible, so taking linear combinations of the moment rows isolates this tuple. Within the resulting columns the exact even vector identifies the column uniquely, by the balanced-digit weight argument in the wide-target checkpoint.

For **every retained column** whose even complement vector delta has at least one coordinate delta_i≤m_i−K, choose the resulting row with even target d_even=delta_even, supported on that column's odd residue tuple. Its diagonal entry is 1. Inside a fixed weight and odd tuple, its entry at another even vector delta' is zero unless delta' is componentwise at least d_even. A linear extension of that order gives an upper triangular minor with unit diagonal, so all these rows are independent. Weight and odd tuple blocks use disjoint columns. This applies to the actual row span on the whole sector; no absence of cancellation against other columns is assumed.

The number of columns not covered by this pivot count is at most K^10 (n+1)^10: every even coordinate must lie in the last K positions, and there are at most n+1 choices per odd letter. This therefore bounds the full sector's compatible dimension from above, even if every unpivoted column contributes a free variable.

## Normalize across all selected sectors

The rank-three parahoric index is q²+q+1 (the number of planes in the three-dimensional residue space, equivalently lines in its dual). The monomial count in the whole space is binomial(n+2,2)^20. Exact integer arithmetic gives

    2^89 (q²+q+1) (U+1)^20 K^10 (n+1)^10 < binomial(n+2,2)^20.

Thus the sectors that demonstrated the failure of the three-digit method now have a small total contribution under the wider equations. The next step is to partition the remaining sectors by whether they admit a comparable forbidden rectangle and to isolate those that do not. No Lean verification, all-sector Hecke estimate, or independent RH proof is claimed.
