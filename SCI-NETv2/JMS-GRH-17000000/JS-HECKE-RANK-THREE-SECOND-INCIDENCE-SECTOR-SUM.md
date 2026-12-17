# JShackleford CMIE: sectorwise second incidence across contraction layers

This extends [the uniform sector calculation](JS-HECKE-RANK-THREE-SECOND-INCIDENCE-POWERS.md) to variable degrees and all first-contraction filtration layers in the same rank-three model. It gives a finite upper-bound formula, not an evaluation of the full bound.

Fix the outside degree vector t and let a_s,b_j be the residual even and odd internal degrees in each odd-to-even pair (j,s=j+1). Use the [exact defect formula](JS-HECKE-RANK-THREE-DEFECT-ZERO-FILTRATION.md), with V=q−1, w_{i,l}=P^((l−i) mod N), and quotient degree D_j=P a_{j+1}+b_j. Quotient exponents E_j obey W_{j+1}=E_j−P a_{j+1}. Keep the original outside degrees t throughout division by first contractions.

## Variable margin
For neighboring odd slots j,k=j+2 and the even target i=k+1 (cyclic indices), define the corner minimum in the full ambient quotient by
```
B_i = sum_{l odd} [w_{i,l}(t_l−b_l) − w_{i,l+1}t_{l+1}]
      + w_{i,j}D_j + w_{i,k}D_k .
```
Indeed, set E_j=E_k=0 and maximize all other E_l to minimize the defect; all their coefficients are strictly negative. This ambient minimum is still a lower bound if the quotient image does not contain every monomial. An excess over hV forces vanishing at the joint projective corner for every Levi translate. If D_j+P²D_k<q+1, substitution on the Frobenius graph and the q+1 projective roots force its relation L_{j,k}. At this one target letter both terms of L_{j,k} shift the defect numerator by −P^(N−1). The joint corner minimum B_i is unchanged after dividing by this relation: the original affine constants are retained and only the two degrees already fixed at exponent zero decrease. The relation is semi-invariant, so this applies to every translate of the quotient after each division.

Consequently set d_j=max(0,ceil((B_i−hV)/P^(N−1))) when the degree guard holds, and use d_j=0 otherwise. If in the iteration a required factor cannot fit, the image is zero. Distinct edge relations are nonassociate primes, so their required powers divide simultaneously. The image dimension is bounded by
```
prod_{j odd} max(0, D_j − P² d_j − d_{j−2} + 1).
```
For the fixed admissible parameters P=2^61−1, N=20, n=P^5, q=P^20, the guard holds in every residual degree tuple: every D_j≤(P+1)n, and (1+P²)(P+1)n<q+1.

## Sum over layers without assuming surjectivity
Filter the compatible source space by powers of the first contraction I_j in one pair. At each depth, divide by the corresponding power and apply that pair's quotient substitution. This gives an injective map from each graded piece into the compatible space in the new ambient ring: the kernel of the substitution is exactly the next multiple and the substitution is equivariant up to a character. Each quotient monomial records W exactly, so any components retained in its image satisfy the old defect bounds. The other first contractions live in disjoint pairs. Apply their filtrations in turn to the successive compatible images. An image need not be closed under the inverse of division: at each step, compatibility of the divided representative in the ambient ring follows from zero defect of the first contraction and invariance of the factor. No division inside a prescribed image is assumed.

This yields a dimension upper bound for the compatible source by summing the displayed product over all depth tuples 0≤e_j≤min(a_{j+1}^{initial},floor(b_j^{initial}/P)), with residual degrees a_{j+1}=a_{j+1}^{initial}−e_j, b_j=b_j^{initial}−P e_j. This is only an upper bound, since the final quotient images need not equal their ambient compatible spaces. Forced first-contraction depths can omit graded pieces already shown to vanish.

Exact integer checks at the fixed admissible parameters compared 400 corner expressions and edge weights across 40 degree/depth tuples, including the previously analyzed uniform tuple. All 40 tuples forced positive powers on at least one edge; the uniform layer recovered the strict ratio between 1/1025 and 1/1024. These finite checks are regressions for the formulas, not a bound for the sum.

**Next mode of attack:** bound the sum without enumerating depth tuples, starting from the affine corner margins and using any further vanishing on the residual quotient spaces. The signed global Hecke estimate and an independent RH proof remain open.
