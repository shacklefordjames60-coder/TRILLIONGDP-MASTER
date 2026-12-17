# JShackleford CMIE: genuine invariant subspace in rank three

This identifies the [finite-difference witness](JS-HECKE-RANK-THREE-COMMON-KERNEL-WITNESS.md) as part of a subspace compatible with the **full** residue Levi, not just the restricted probes. Thus no additional shear within this Levi will eliminate these vectors. This is a lower-dimensional structural result, not a counterexample to the required dimension bound.

Use the fixed admissible case P=p=2^61−1, N=20, n=P^5, U=floor(P²/8), m=P²U. The even block degree is m and the odd outside degree is 1 in each neighboring odd-to-even pair. For an odd letter j and its even successor s write (u,v) and (X,Y) for the first and second block variables in the two letters. The [pinned representation](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/TwistingData.lean#L121-L146) uses a matrix and its inverse transpose at the even and odd letters respectively, with embeddings related by the P-power map around the cycle. Consequently
```
I_j = X u^P + Y v^P
```
is invariant under the two-row block: in column-variable convention, the two transformed variable vectors are G_s^T (X,Y) and G_j^(-1)(u,v), with G_s=G_j^(P) entrywise. This includes the cyclic last-to-first pair by the residue Frobenius relation. The scalar block only rescales the fixed outside monomials.

## A compatible module

In each pair take I_j^m times every binary form of degree n−1−Pm in the odd variables, with the prescribed outside monomials understood. Their tensor product stays in this space under every Levi transformation. Multiplication by a nonzero polynomial is injective, so its dimension is exactly (n−Pm)^10.

To check the support, write y_s for the distinguished even exponent and z_j for the opposite odd exponent. Every monomial in the space has z_j≥P y_s from the factor I_j^m. Every even difference of selected minus opposite exponents is at most 2m−n, and the odd differences are at most 1. At an even i use the immediate predecessor weight w=P^19: the contribution −wP y_i/(q−1) cancels the distinguished exponent with a remainder −y_i/(q−1). Bounding all positive odd contributions and all even differences gives
```
defect_even ≤ −y_i/(q−1) + (2m−n+P)/(P²−1) < 0.
```
At an odd i the distinguished exponent is 1, so
```
defect_odd ≤ 1 + [P(2m−n)+1]/(P²−1) < 0.
```
Both strict inequalities and nonnegative residual degree were checked by exact integer arithmetic at the stated prime. The contraction identity also replayed over all 2,544 invertible two-by-two matrices across three small prime fields on test vectors.

The previous finite-difference vector is recovered by choosing the odd monomial u^(C−P³U) v^(n−1−C) with C=floor(n/2), and expanding I_j^m=(X^(P²)u^(P³)+Y^(P²)v^(P³))^U. Undoing the sign rescaling on the odd columns changes the alternating binomial signs into a single global sign per pair, as P is odd.

**Research decision:** don't try to eliminate this witness with higher digits or more shear probes. It is allowed by the exact space. Instead account for the invariant module first, then estimate the dimension of what remains. No Lean verification, uniform upper bound, or independent Riemann proof is claimed.
