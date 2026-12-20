# JShackleford CMIE: where weighted return moments do and do not give a Smith certificate

Let T be the unscaled marked weighted correspondence, T_rev its rational reverse correspondence, and C its unweighted incidence. Consider Y=p^a T and Z=p^b T_rev on a common free integral lattice over a discrete valuation ring with v(p)=1. **Assume both maps preserve the lattice.** The source normalizes the forward operator, but this note does not identify a usable reverse exponent b on the actual lattice. Put B=YZ, c=a+b, and d equal to the dimension of one weight fiber. The preceding [short return result](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/commit/ee97c0dc43872d374638c78d5f50aab0218dd47e) gives
    Tr(B^i) = p^(ci) d Tr((C C^T)^i)
for i≤499. Interpret this as a characteristic-zero identity by comparing the algebraic weights in the two embeddings; the local closed products equal identity already as rational transporters.

Define e_j(A) as the signed characteristic coefficient equal to the sum of principal j-by-j minors, with e_0=1. Newton's identity
    j e_j(A) = sum_{i=1}^j (−1)^(i−1) e_(j−i)(A) Tr(A^i)
determines coefficients through order 499 over characteristic zero, using exact division before any modular reduction. It shows
    e_j(B) = p^(cj) e_j((C C^T) repeated in d diagonal blocks)
through that order, so the scalar on the right after dividing by p^(cj) is an integer. Integer traces alone would not justify that inference; the comparison to the actual integer matrix does.

For a lattice map A write μ_j(A) for the least valuation of its j-minors, the sum of the j smallest Smith valuations. Integral right multiplication and Cauchy–Binet imply μ_j(Y)≤μ_j(B), and the principal-minor sum gives μ_j(B)≤v(e_j(B)). For finite v(e_j(B)), a truncation threshold h>0 then guarantees at least max(0, j−floor(v(e_j(B))/h)) of the first j Smith valuations of Y are strictly below h. A vanishing coefficient supplies no certificate. This is a one-sided test: a high coefficient valuation does not rule out low Smith valuations.

**Obstruction for the intended use:** v(e_j(B))≥cj, so for h≤c this particular test cannot certify even one Smith direction below h, regardless of how many short return moments are computed. To make the test potentially useful one needs a certified smaller total scale c than the target precision h, or a different integral comparison that avoids both normalization losses. No equivalent statement about weighted colength follows from the complex rank bound alone.

Validation: 900 exact comparisons of Newton recurrence against direct coefficient expansion on integer diagonal examples (four primes, dimensions 1–9, mixed valuations). These check the arithmetic, not availability of an integral reverse on the target. The marked pairing, weighted bound and independent-proof status are unchanged.
