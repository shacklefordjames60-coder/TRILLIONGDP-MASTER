# Filling: split-place residue lifts

In the [pinned Filling setup](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/Spanning/Unfolding/Setup.lean#L207-L271), the map reduction is from the integral finite adelic lattice stabilizer to GL on each chosen residue field. The chosen places and their conjugates are disjoint. The [lattice-basis matrix](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/Spanning/Bessel/Basic.lean#L664-L669) supplies the following symbolic construction for this map, independently of the class-count and moment conditions.

The full Gram matrix J has integer entries. After reindexing, it is the sum of hyperbolic planes, unit diagonal entries, and the block [[0,-1],[-1,-N]]. Each plane and this last block have determinant -1. In particular J and its inverse are integral even at primes dividing N. There is no need to invert N or to change to the rational basis.

Identify the completions at a chosen w and its conjugate via conjugation, so the involution on the pair exchanges the factors, and J is the same symmetric matrix in both. Lift the specified residue matrix at w entrywise to A over the valuation ring. The determinant has nonzero residue, so A is invertible over that ring. At the conjugate place, in the identified coordinates, take B defined by
```
B^T = J A^(-1) J^(-1).
```
Then B^T J A = J exactly, and transposition also gives A^T J B = J. B and its inverse are integral. Apply this construction independently on every chosen-conjugate pair and use the identity elsewhere. Finite support ensures this defines an integral finite adelic matrix and inverse; the unitary identity holds at every place. The reduction at each chosen place is exactly its input, so this gives surjectivity of the source reduction in ordinary mathematics. This does not construct rational class representatives and does not assume strong approximation or a lift over the global ring of integers.

As a consequence, in the fully split case with f chosen places above each p_i and d=2ρ+k+1, the finite index of principalLevel in the lattice stabilizer is the product over i=0,1 of (∏_{j=0}^{d-1}(p_i^d-p_i^j))^f, by the kernel and independent-column count. This is not the source-level index in H or the reduced Bessel subgroup order used in the moments.

Offline cross-check: all invertible residue 2×2 matrices at p=2,3,5,7; lift to Z/p² using entries in 0..p−1, with N=0,1,p+1. The conjugate equation held in all 7,650 checks. No Lean replay, actual class or pairing values, or new benchmark bound.
