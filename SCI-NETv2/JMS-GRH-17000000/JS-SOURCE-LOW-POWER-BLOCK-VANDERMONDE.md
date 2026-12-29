# JS-SOURCE-LOW-POWER-BLOCK-VANDERMONDE
2026-12-29 05:30 ET — JMS-GRH-17000000 research checkpoint; source-dependent, not a new RH proof.

## Scope and pinned evidence
- RH source: https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/UpperBound/ElementaryDivisors/Depth.lean
- Tau Ceti: https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/NumberTheory/ThetaLift/FrobeniusCycle/DeepCost.lean
The RH theorem transports the coefficient vector/action to Tau Ceti. Tau Ceti proves the deep-cost statement using unipotent translations and a weighted multiplicity Nullstellensatz. The present note independently derives a compact rank certificate for its intermediate lowPowerForms span; it does not provide the missing genuine weighted Hecke pairing.

## Shared high-block matrix and sparse determinant witness
Write k=2r+m, and fix a target letter i. Choose J_u=2u+epsilon, 0<=u<r, epsilon in {0,1}, such that i-J_u is an even letter (mod N). Thus J_u<2r. The high-column equations at letter i have the same r x r coefficient matrix for every high column l:
M_i[u,b]=X(b,i-J_u)^(P^J_u).
These equations are below the high-variable order P^(2r). The middle coordinate equations use j=0, below order P, with a single nonzero middle pivot per b. Order the unknown residue coordinates by the m high groups then the r middle entries. The selected coefficient matrix is block lower triangular, with diagonal blocks M_i repeated m times and a diagonal middle block D_i. Hence det = det(M_i)^m prod_b D_i[b,b], up to the chosen row/column ordering. The high matrix can be factored once per i and reused across all columns.

To certify nonvanishing of the generic determinant, specialize the shallow X(b,s) for b<r to t^b, for every relevant s, over the polynomial ring in a transcendental t. This is a determinant witness, not a faithful specialization of an arbitrary form. Set z_u=t^(P^J_u). Then M_i[u,b]=z_u^b and det M_i becomes prod_{u<v}(z_v-z_u). Every factor is nonzero because P>1 and J_u distinct. The highest-degree term has coefficient +1 and degree sum_u u P^J_u. Equivalently the rearrangement inequality gives the unique maximal permutation term. This remains valid if the letters wrap modulo N, and over the source's characteristic p. Middle pivots are signed shallow variables, nonzero generically, and may be specialized consistently by setting odd-letter middle shallow variables equal to 1. Therefore the generic block determinant is nonzero. For an arbitrary form the original injective fraction-field specialization is still needed; one must not use the t-only witness to assume the form survives.

At this one determinant witness, the high residue vector is recoverable as the coefficient vector of the degree<r interpolation polynomial Q_l(z) from values Q_l(z_u); Lagrange denominators prod_{v!=u}(z_u-z_v) are explicitly nonzero. The general symbolic matrix is not literally Vandermonde; use a generic solve there. Subtract the high-coordinate contribution from the middle rows, then divide by their nonzero pivots. No enumeration of q^(r(m+1)) residue families is needed for this rank certificate. The source still needs its vanishing/multiplicity argument, not just the rank witness.

## Exact model checks and limitations
P in {13,17,169,289}, r=1..7, both parity choices: 56 fixtures; 47,304 signed permutation terms enumerated; 56 unique-leading-term checks. For r<=6, 48 independent sparse product comparisons, 6,984 nonzero coefficient comparisons. All passed in exact integer polynomial arithmetic; reduction mod p preserves the unit leading coefficient. These are finite arithmetic tests of the determinant specialization, not Lean compilation or Hecke matrix replay. The argument above applies symbolically to arbitrary r>=1; r=0 is vacuous for the span.

## Benchmark and next
Previous normalized global source remainder <=0.169356856759 at L=128 is unchanged. Reconstructed independent benchmark remains 1048.26974 versus target 2. No new principal-level pairing or proof obtained. Next: inspect the actual marked-place local operator construction and evidence for its coefficient extraction rather than optimize source constants further; distinguish a symbolic source bridge from an independently computed pairing.
