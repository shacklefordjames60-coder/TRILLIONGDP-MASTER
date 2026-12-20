# JShackleford endpoint-budget optimality test

Status: exact obstruction for the **abstract** truncated-budget relaxation, not for the actual weighted pairing and not a Lean replay or an independent RH proof.

The [previous checkpoint](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/commit/42f3ec6fb4926de0433902da11c599e5e3d3a52e) bounded truncated colength for A B C over a DVR. Under just the two endpoint determinant caps t,u, common rank d, cutoff m, and a middle condition that at most k Smith exponents exceed c, the best universal upper bound is exactly

    min(dm, t+u + d min(m,c) + min(k,d) max(0,m−c)).

The same is true under the previous equivalent middle condition that π^c times the ambient lattice lies in the middle image plus a span on at most k vectors. This describes a worst case over admissible matrices; it is not a lower bound on the Hecke operator. All lengths are in units of one uniformizer.

Upper bound: use subadditivity of truncated colength as before and cap by dm. Attainment: take B diagonal, with min(k,d) entries of valuation m and all remaining entries of valuation min(m,c) (if m≤c, all entries may have valuation m). These entries satisfy the generator condition using the exceptional coordinate vectors. Each i-th coordinate has spare loss budget m−ν(B_ii). Put up to t units of endpoint valuation in A across these coordinates, then up to u in C across the remaining space. Every integer amount up to the sum of nonnegative integer spare budgets is achievable by greedily filling the coordinates. With both endpoints diagonal, each unit contributes one until all coordinates reach m. The construction permits full-rank matrices throughout, with determinant valuations at or below the individual caps. If exact endpoint totals are prescribed and d>0, any unused valuation beyond saturation can be put on a diagonal coordinate without changing its truncated value.

Finite replay: 4,366 parameter cases over d=1…3, m=0…3, c=0…m+1, k=0…d and integer endpoint caps from 0 to dm. Enumerate each diagonal's exponent profile in {0,…,m}^d and maximize sum_i min(m, A_i+B_i+C_i) subject to the caps and exceptional count. All maxima matched.

Decision: discard further rearrangements of the same scalar caps as a faster route. To improve the actual pairing bound, use either smaller certified budgets or additional structure that prevents the diagonal alignment used above. A specific structure to look for in the [pinned factorization](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean#L547-L601) is whether exceptional directions in the middle must overlap endpoint defects on the same truncated coordinates, where double loss saturates. This remains unverified.
