# JShackleford CMIE: exact residue shear system in rank three

**Result.** For k=3,r=1 the actual Levi compatibility condition reduces to an explicit modular-binomial linear system, with no need to enumerate the group. This is an algebraic reduction; it does not bound its rank uniformly.

## One triangular direction preserves the allowed support

Fix the degree outside the two-row block in each letter. The Levi acts separately on each of these sectors. Let m_s be the remaining degree in the two-row block. Use j_s for the exponent on its first row at even letters, and on its second row at odd letters. The boundary-defect formula is nondecreasing in every j_s: at even s the selected exponent increases with j_s; at odd s the opposite exponent is m_s−j_s and decreases with j_s. The distinguished contribution at i is also nondecreasing. Hence the set of allowed indices is downward closed in j.

With the [pinned column convention](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/TwistingData.lean#L121-L187), a lower triangular block acts at even letters by substitutions that can only decrease j_s. At odd letters its inverse transpose is upper triangular and again the substitutions can only decrease j_s. Consequently the lower triangular subgroup B preserves the allowed coordinate subspace in every sector. The one-row block acts diagonally and can be omitted.

## Compress all the remaining constraints

Over the residue field of q elements, each left coset of B has one representative
`u(t)=[[1,t],[0,1]]` with t in the field, or the row swap w. Indeed, the projective class of the first row indexes the left cosets. Thus Levi compatibility is exactly the condition that the u(t) and w translates have allowed support. The swap takes j to m−j, up to nonzero scalars if a signed representative is chosen. The tests at identity and w let us first retain only columns a for which both a and m−a are allowed.

For the u(t) tests, set the even/odd sign ε_s to +1/−1 respectively and identify t with its image under the first residue embedding. The pinned Frobenius congruence gives the parameter t^(P^s) at letter s. From the binomial theorem the coefficient at a forbidden target b is the polynomial

    sum_{a≤b} F_a · product_s [binomial(m_s−a_s,b_s−a_s) ε_s^(b_s−a_s)]
                         · t^(sum_s P^s (b_s−a_s)).

All inequalities here are componentwise. Over the residue field, the functions t^e on the q-element subfield are represented by degree <q polynomials: exponent zero stays zero, and positive e becomes 1+((e−1) mod (q−1)). The functions for the q distinct representatives are linearly independent by the root bound, including when the coefficient field extends the subfield. Therefore impose one linear equation for each occupied exponent class of each forbidden b, summing the displayed coefficients in that class. This modular-binomial matrix has kernel exactly the compatible space on the retained columns. Zero and positive multiples of q−1 must not be put in the same class.

The reduction keeps the real mixing that the permutation-only shortcut lost. A finite algebra check factored all 480 invertible 2×2 matrices over F_5 into the asserted coset forms, and checked 2,860 local coefficients against repeated multiplication. These are checks of substeps, not a Lean run or a bound for the genuine global operator.

**Next faster step:** show a uniformly large set of independent bucket rows, beginning with pivots that survive Lucas digit restrictions. Only a proof of that dimension estimate, followed by the remaining global arithmetic argument, could advance the independent RH claim.
