# JShackleford CMIE: a whole-sector vanishing test for the Levi defect space

Unlike the previous single-output digit test, this applies directly to the residue-field Levi action and cross-defect model in [DefectCount at the pinned upstream commit](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/DefectCount.lean). It is a direct proof of one necessary sector condition, not the upstream uniform dimension bound. No Lean rebuild was run.

## Statement

For each letter s fix the left and right block degrees L_s and R_s. Let M_s be the degree of the block containing the distinguished cross coordinate (right at even letters, left at odd letters). Let D_s be the other block degree. Fix i and let w_{is}=P^((s-i) mod N), q=P^N. If M_i<q and
```
q M_i - sum_s w_{is} D_s > (q-1) H,
```
then the entire sector contributes zero to S_H, where S_H requires cross-defect at most H in every Levi translate. Thus every nonzero sector in the upstream size regime n^4 <= q satisfies every corresponding weak inequality.

## Proof

Extract all monomials in which the full distinguished block degree M_i at letter i is on its boundary variable. For any such monomial write a_s for the exponent of the distinguished block's boundary variable and b_s for the exponent of the other boundary variable at letter s. The cross defect at i is
```
M_i + sum_s w_{is} (a_s-b_s)/(q-1)
>= (q M_i - sum_s w_{is} D_s)/(q-1),
```
since a_i=M_i, each other a_s is nonnegative, and b_s<=D_s. Consequently the entire extraction is forbidden if the strict inequality holds.

Treat the original f as a polynomial in that block's variables at letter i with coefficients in the other variables. Vary a Levi transvection family in the active block, replacing each non-boundary variable at i by itself plus a parameter times the boundary variable and fixing the boundary variable. These shears commute; choose their preimages in the finite-field Levi using the inverse transpose where necessary. Frobenius on the field is bijective, so parameters at i take every tuple in F_q. For a fixed parameter tuple the substitutions at every other letter are invertible and commute with extraction at i. They cannot turn a nonzero extracted polynomial into zero. The extraction at i therefore amounts to specializing the boundary coordinate to 1 and the other coordinates of that block to the chosen tuple, with the coefficient variables left unchanged. Each parameter degree is at most M_i<q. Vanishing at all tuples forces this polynomial to be zero by repeated one-variable interpolation. Homogeneity of degree M_i makes dehomogenization in the boundary coordinate injective. Thus f was zero. For a one-dimensional block, the extraction already includes the full sector, and no parameters are needed.

The key shortcut is forbidding an entire projection, then undoing the other letters' invertible substitutions. It does not require distinguishing collisions between parameter powers across letters. If the displayed inequality fails, the test gives no guarantee: some extracted monomials can be allowed. In particular this result alone does not recover the needed full dimension estimate.

## Verification and next test

Checked the numerator inequality on 9,600 exact synthetic boundary configurations at cyclic lengths 2, 4 and 6; 4,804 attained equality. This checks the arithmetic of the lower bound alongside the proof, not the combined Hecke estimate. Next: replace the all-or-nothing projection with a triangular family of extractions to bound positive-dimensional sectors that pass the test. No independent RH proof or certification follows.
