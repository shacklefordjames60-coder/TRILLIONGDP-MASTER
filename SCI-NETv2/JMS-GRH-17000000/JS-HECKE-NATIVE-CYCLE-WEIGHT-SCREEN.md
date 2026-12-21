# JShackleford CMIE — native cycle and weight feasibility

The [source size conditions](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/HeckeEdges.lean#L755-L787) and the [joint size screen](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/b72a973d439315022e16923a0261a51ac5cc2f96/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-JOINT-DEGREE-THETA-SCREEN.md) give a faster rejection test for a proposed tuple (P,N,r), with q=P^N, before choosing weights. In the native application the cyclic alternation of even and odd embeddings forces N even: traversing all N steps returns to the initial parity. Since the last screen gives N>12r, this tightens the integer floor to N≥12r+2 for the alternating cycle.

For a fixed tuple, set A=floor(q^(1/4)), the exact integer fourth root. Those size inequalities permit some positive integer a and 0<θ≤1 at integer weight k exactly when

    2r ≤ k ≤ A^(1/5) / (N log(q) P^(3r/5)).

Indeed θ=1 makes the lower bound on a smallest, while a=A is the largest feasible integer. Comparing at k=2r is consequently enough to rule out every possible k, without trying weights. A passing comparison gives an interval of possible weights for those inequalities only; it is not permission to substitute another k or a into a fixed Data record.

For a rejection test avoiding extraction of A, raise the size condition at k=2r, θ=1 to the fourth power and replace A^4 by the looser q. Since log(P)>2/3 for integer P≥2 (the strict midpoint integral bound for 1/x over [1,2]), the following strict necessary inequality results:

    (4 N^2 r)^20 < 3^20 P^(N-12r).

If the inequality is false, no allowed pair of positive integer weights can fix the size failure. If true, the fourth-root screen can still reject. Compare integer powers symbolically or by directed enclosures when expansion is impractical. None of these checks supplies an actual marked place, class representative, or pairing; no benchmark change or independent proof.
