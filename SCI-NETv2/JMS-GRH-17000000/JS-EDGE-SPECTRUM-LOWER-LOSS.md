# JShackleford / Miles — cancellation-independent lower loss from exact edge spectrum
2026-12-27 09:30 ET. Structural arithmetic lower diagnostic for the genuine source edge operator under its local hypotheses, not an instantiated global matrix or an independent RH proof.

Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207:
New/UpperBound/Divisibility/HeckeEdges.lean, h_edge within isOntoUpToColength_scaledHeckeOperator_of_frobeniusCycle;
New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean, depthPower and edgeHeckeOperator;
New/UpperBound/ElementaryDivisors/TwistingData.lean, deepIndicator, depth, letterRep;
New/UpperBound/ElementaryDivisors/Depth.lean, divisorConstant.
Predecessor cb43316403a7b15e1fb1a137fff62033fb4a926b.

## Actual single-edge Smith spectrum without the rational-part matrix
The source factorization of each edge weight is the tensor of an invertible transition on a residual index set H with the transpose of an origin letter representation, diagonal p^depth, and terminus letter representation product. Every letterRep(g) has an integral inverse letterRep(g^-1). Hence over a finite discrete valuation coefficient realization, the individual edge has exactly the elementary powers p^depth (each repeated |H|); the transpose and integral unit factors cannot change them. This does not say the Smith form of the sum equals that of the individual edge.

For each letter with d deep and k−d shallow variables and total degree n, the count of monomials of depth t is
 f_d(t)=binom(t+d−1,d−1) * binom(n−t+k−d−1,k−d−1).
There are N/2 letters each with d=r and d=k−r. Write F_d(z)=sum_{t=0}^n f_d(t) z^t, M=binom(n+k−1,k−1)^N. The exact edge depth multiplicity polynomial is (F_r F_(k−r))^(N/2). If L(t) is the cumulative number of depths strictly below t, the normalized p-adic image length modulo p^J of a single edge is |H| sum_{t=1}^J L(t). This gives an exact invariant of any real edge with the source factorization, even if its rational transport is unavailable.

## Aggregate lower diagnostic, no noncancellation assumption
Let X denote all source classes, D_par the number of parahoric cosets, and A the global scaled Hecke map. There are |X|D_par edge summands, each acting from one class to another. The image of the sum modulo p^J lies inside the sum of the images of all summands. Length is subadditive, also when the images overlap. Therefore
 C_J(A)/( |X| |H| M ) >= max(0, J − D_par * sum_{t=1}^J L(t)/M)
 >= max(0, J(1−D_par L(J)/M)).
This is a lower obstruction on attainable loss, not the upper certificate needed for RH. Over a ramified discrete coefficient extension, use uniformizer depth eJ and divide lengths by e.

Let D=Nk/2 (total number of deep variables). For each fixed assignment to deep variables with total depth<J, the fraction of all monomials completing that assignment is at most (k/n)^D, by bounding the ratio of shallow composition counts in each letter by product_{i=s}^{k−1} i/(n+i)≤(k/n)^(k−s). There are binom(J−1+D,D) such assignments (ignoring individual-letter caps only increases the count). Thus
 L(J)/M ≤ binom(J−1+D,D)(k/n)^D ≤ [3*(2J/(N n)+k/n)]^D.
The final bound uses e<3 and binom(m,D)≤(e m/D)^D.

D_par is the Gaussian binomial for r-subspaces of a k-space over q=P^N. D_par≤4 q^(r(k−r)); indeed the inverse product of (1−q^-i) over i>=1 is below 4 (first three factors at q=2, then the tail product at least 1−1/8). Hence
 D_par L(J)/M ≤ 4 [3 P^(2r) (2J/(N n)+k/n)]^D.
If n≥24 k P^(2r) and J=floor(N n/(8 P^(2r)))≥1, this is ≤4(7/8)^D. At D≥32, the lower loss is already at least 94% of J per coordinate. It is unavoidable even with favorable cancellation, since individual edge ranks cannot fill enough of the module at this depth. The source's upper allowance is much larger; this does not contradict its theorem.

At the previously used abstract rank-three fixture k=3,r=1,N=400,P=5,n=5^100, J=2n, D=600, and the missing-image fraction bound gives C_J(A)/dimension ≥ J*(1−6.411e-35). This is an abstract fixture-scale lower diagnostic, not an actual principal-level pairing or a new benchmark value. More generally the same inequality applies to the true local invariants if the genuine admissible instance is supplied. It rules out expecting the operator to be nearly unimodular at this depth; seeking a sufficiently small but nonzero loss is the correct aim.

Validation: exact depth-count convolutions on 243 finite parameter fixtures; 5,103 exact cumulative-composition comparisons; 120 exact Gaussian-binomial inequalities. No weighted global matrix was fabricated. The separate reconstructed benchmark stays 1048.26974 vs 2. Next: use the exact depth profile to narrow the precision range requiring a genuine pairing certificate or construct an actual leading-coefficient sum; do not pursue single-edge noncancellation as proof of global rank.
