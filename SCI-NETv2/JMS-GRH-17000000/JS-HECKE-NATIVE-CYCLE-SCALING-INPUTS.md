# JShackleford CMIE — pin the native cycle size and scaling inputs

This is a source-level audit of which numbers have to accompany an exceptional-prime edge, not another simulated matrix. Use [the existing exact a-place fiber count](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/6557ea2291f2b07f9005890a1a9f0c072b5afcb5/SCI-NETv2/JMS-GRH-17000000/JS-EXCEPTIONAL-ORBIT-FIBER-COUNT.md), [the marked-prime scaling definition and orbit norm](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L78-L95), and [the cycle theorem](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/HeckeEdges.lean#L755-L787).

Let O be the full order of the place of −p and d0 the odd order modulo q0. Each conjugate pair that occurs in the a-place image has O/(2d0) a-place labels on each side. For one marked place the theorem's Q contains both sides, and its t is a bijection, so the cycle length (the theorem's local N, not the global level prime D.N) must be N=O/d0. The scaling exponent for that place is aN/2. In particular it is independent of which side is selected. The actual orientation is still needed for embeddings and matrix records. Summing over a full mark gives a·(#a-places)/2.

By the source orbit norm, the residue field size is q=p^O. The source Frobenius cycle uses P=p^(frobExp) and P^N=q. Therefore its frobExp must be d0, not O and not N. These equalities check native metadata before looking at any class representative; they neither build T nor verify its alternating embedding congruences.

For the exact size gate in the source, the equivalent log-domain inequalities (natural logs, positive inputs) are
  4 log a ≤ O log p,
  5 [log N + log k + log(O log p) − log θ] + 3r d0 log p ≤ log a.
Validated interval logs can reject or certify these numerical inequalities without expanding the huge field size or computing p^(3r d0). Strictly overlapping intervals remain unresolved. The other hypotheses 0<r, 2r≤k and 0<θ≤1 still apply. The divisor constant uses P=p^d0: N a (p^(−2r d0)+r²/(k p^d0)). Do not swap P and q.

This pins a small, orientation-independent portion of the native input request, but the actual admissible record, marked embedding/cycle witness, and rational edge matrix are still missing. No Lean replay, native pairing, benchmark change, or independent proof is claimed.
