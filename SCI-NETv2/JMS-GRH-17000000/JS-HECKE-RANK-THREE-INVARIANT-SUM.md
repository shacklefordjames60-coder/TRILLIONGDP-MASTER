# JShackleford CMIE: sum the rank-three pair-invariant modules

This generalizes the [one-sector invariant subspace](JS-HECKE-RANK-THREE-PAIR-INVARIANT-SUBSPACE.md) and counts a direct sum of genuine compatible modules without enumerating sectors. At the fixed sample prime their normalized dimension is below 2^-1819. This measures the constructed family only, not all invariants or the full residue space.

Use the previous parameters P=p=2^61−1, N=20, n=P^5 and q=P^20. Let M=floor(n/(P+2)). At each even s independently choose the block degree m_s in [0,M]; at its preceding odd letter j independently choose the outside degree t_j in [0,M]. In the pair insert the invariant I_j^m_s and multiply it by every odd binary form of degree n−t_j−Pm_s. This degree is nonnegative because (P+1)M≤n. Retain the chosen outside monomials. The full residue Levi preserves the resulting tensor product in each sector.

In every supported monomial, the previous odd opposite exponent is at least P times the distinguished even exponent. Even weight differences are at most 2M−n, and odd differences at most M. At an even i, the immediate predecessor's negative contribution cancels its distinguished exponent, leaving
```
defect_even ≤ −y_i/(q−1) + [(P+2)M−n]/(P²−1) ≤ 0.
```
At an odd i there is no need for this cancellation:
```
defect_odd ≤ M + [P(2M−n)+M]/(P²−1)
           = P[(P+2)M−n]/(P²−1) ≤ 0.
```
Thus every such sector module is compatible at the actual nonnegative cutoff.

For a pair the dimension is n−t_j−Pm_s+1, by injective multiplication by the nonzero invariant. Distinct degree tuples belong to disjoint coordinate sectors. Summing factors exactly:
```
B = sum_{m,t=0}^M (n−t−Pm+1)
  = (M+1)^2 [n+1−(P+1)M/2].
```
The constructed direct sum has dimension B^10. Its parahoric-normalized dimension is (q²+q+1)B^10/binomial(n+2,2)^20; integer arithmetic places it between 2^-1820 and 2^-1819 at the sample parameters. In particular it is a genuine contribution, but removing just this family cannot account for the large gap in the upper bound.

**Next fastest route:** use contraction divisibility to organize the quotient of each sector by its invariant part, rather than testing whether members of this part can be eliminated. No formal Lean replay, full dimension bound, or independent RH proof.
