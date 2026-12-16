# JShackleford CMIE: single-copy degree in the Frobenius contraction

Dec 16 Eastern. An independent degree count for the published substitution operator; it is not an independent proof of its weighted filtration, Hecke rank, or RH.

Let N=2ℓ>0, k≥2, and j be one generic matrix copy. Factor d of letter s uses **only** copy s−d mod N and is homogeneous in that copy of degree P^d, even after conjugating by constant matrices. In a fixed letter s, the factors run over d=0,…,ℓ (or the initial part d<ℓ for a shallow row). Since ℓ<N, j occurs at most once at that letter. Conversely, for each d=0,…,ℓ it occurs only at letter s=j+d mod N.

For even s a product of letter factors uses at most P^d degree in j: in each matrix-product term a factor is selected once. For odd s the transposed adjugate is a determinant of size k−1, so it uses at most (k−1)P^d degree in j. These bounds hold for each entry separately even if different rows have different factor counts. The entries of an n-th symmetric power are sums of products of n such entries, so multiply these bounds by n. The Kronecker product across letters multiplies one entry per letter. Therefore the degree in the fixed copy j is at most
```
D_j = n Σ_{d=0}^ℓ b(j+d) P^d,
b(s)=1 for even s and k−1 for odd s.
```
In particular a common cutoff is D_* = n(k−1) Σ_{d=0}^ℓ P^d < 2n(k−1)P^ℓ, instead of Nnk(ℓ+2)P^ℓ. A linear functional in the other copies cannot increase degree in j, because it evaluates only their coefficients and leaves the j monomials unchanged. Changes of frame, further linear combinations, and pairing with a coefficient vector multiply only by constants in the generic variables, and do not increase D_j either. Thus the cutoff applies directly to each one-copy polynomial in the insertion congruence.

**Consequence for the faster path.** The invariant-average constructor can use a degree cutoff D_* (or the maximum over the D_j), and the digit-place denominator bound B(k²,p,D_*) from the earlier checkpoint. The hypotheses D_*+k≤q and D_*<p^f still follow from the published larger cutoff, so no new residue samples are required. A degree-sensitive implementation can compute D_j by two geometric sums for the two parities rather than testing word supports or expanding a Kronecker matrix. There is no claim that this weakens the *other* published size hypotheses: the weighted Gauss-level estimate uses them independently. Do not assume the derivative/weight estimates follow just from the smaller degree.

Sources: [actual letter factors and row-dependent truncation](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/FrobeniusFactors.lean#L71-L96); [published broader degree bound](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/FrobeniusFactors.lean#L789-L817); [where that cutoff enters averaging](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/AveragingMap.lean#L579-L614). No Lean run or genuine edge instance certified.
