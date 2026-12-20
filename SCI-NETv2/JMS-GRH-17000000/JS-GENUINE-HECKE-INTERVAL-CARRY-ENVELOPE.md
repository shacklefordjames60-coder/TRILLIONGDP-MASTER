# JShackleford interval carry envelope

Status: rigorous upper envelope for the finite defect-cone count, checked at small sizes. Not evaluated against the source volume estimate at genuine sizes and not an independent proof.

[Explicit state materialization](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/commit/58b5e065b079ae2a1382615c91558c666871fd31) is infeasible even on a rank-three subfamily. Partition the bounded carry range into disjoint integer boxes instead. A box-edge weight can be certified without listing the states or degree-n monomials inside either box.

For first and second carry boxes X=[l,u], Y=[L,U], the recurrence of the [fixed carry edge](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/commit/b94f71c583b823746588d75891a05c7d82a67f47) forces the signed exponent difference d_j into
    [P L_j−(P−1)−u_j, P U_j−l_j].
Reverse and negate these bounds for odd letters to obtain bounds on α_(j+1)−α_j. The pivot test forces α_(v_j)≤h_j−l_j. Start with 0≤α_i≤n and propagate lower and upper bounds through these adjacent-difference constraints; every propagation step preserves all feasible solutions. Any inconsistent coordinate interval gives a zero edge weight. Otherwise upper-bound the box edge by the count of degree-n monomials inside the propagated independent coordinate intervals. For coordinate lower bounds b_i and upper bounds B_i, compute it exactly by inclusion–exclusion: sum over subsets S of the coordinates of (-1)^|S| times
    C(n−sum_i b_i−sum_(i∈S)(B_i−b_i+1)+k−1,k−1),
taking terms with negative remaining degree as zero. This uses only interval arithmetic and at most 2^k binomial terms per box edge; there is no iteration up to n. It is an upper bound on the number of transitions into Y from every fixed state in X, not an exact sum over all starts.

For each letter let E_i be the resulting nonnegative weighted box matrix. A closed carry path with initial carry X lies on a closed sequence of boxes. Conditional on any specific initial carry in X and a given box sequence, multiply the successive upper bounds to dominate the number of labeled paths (relaxing equality with the exact initial carry at the end). Therefore the full count is at most
    sum_X |X| · (E_0 E_1 … E_(N−1))[X,X].
Ignoring the boundary flags only enlarges the bound. Also cap by the total monomial count e. The parity-constant source tests permit pairing matrices and repeated squaring if the same partition and thresholds are used every two letters. This does not guarantee a net gain: box relaxation may introduce too many spurious paths, so compare to the pinned source cap before use.

Finite replay: 1,944 rank-three box pairs over n=0…8, P∈{2,3,5}, both parities. All envelope weights dominated the exact worst fixed-state transition count; 1,824 beat the unconstrained monomial weight, including empty transitions. The global comparison remains open.
