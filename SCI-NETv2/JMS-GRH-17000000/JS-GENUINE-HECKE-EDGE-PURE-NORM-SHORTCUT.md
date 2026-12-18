# JShackleford CMIE: compress a genuine edge coefficient to two local minors

For the [exceptional prime 535,919 seed](JS-GENUINE-HECKE-EXCEPTIONAL-PRIME-ORBIT-SEED.md), the block exponent is 1. This derives a symbolic shortcut for a **single edge** with a concrete edge record as input. It does not produce that record or replay the whole normalized Hecke operator. The fixed-grid upper bound is unchanged.

## A coefficient accessible without expanding the orbit

In the pinned [edge identity](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/HeckeEdges.lean#L795-L845), fix one edge (x,b), and let G,H be its origin and terminus basis changes. Let M be the off-orbit integral invertible transition matrix, and let a be the degree at every letter. Choose input and output exponent vectors pure at each letter (a copies of one variable), using a constant coordinate pair (i0,j0) at even letters and a possibly different constant pair (i1,j1) at odd letters. Rows and columns are those of the letter coefficient block, whose upstream entry is indexed by (J j).1 then (J i).1, in that order. The [letter matrices](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/TwistingData.lean#L123-L155) use G,H on even letters and G^{-T},H^{-T} on odd letters.

Work first over the valuation ring. The depth diagonal factors by letter with p on the appropriate deep coordinates. By functoriality of symmetric powers, the pure-to-pure coefficient of a single letter is the a-th power of the matching entry of the product of its three k×k matrices: a pure input gives one linear form raised to the a-th power, whose pure output coefficient is that entry to power a. Multiply across letters and multiply the independent off-orbit coefficient M_{ij} from the pinned identity.

For a unit/zero test, reduce modulo the **maximal ideal**. Let E0 be the diagonal projector onto coordinates b<r and E1 onto b≥r, the complementary shallow sets. Before transporting to the residue of the coefficient ring, form just two scalars in the residue field of W:
```
z0 = (G E0 H)[i0,j0] mod the maximal ideal
z1 = (G^{-T} E1 H^{-T})[i1,j1] mod the maximal ideal
```
Let β be reduction of the embedding at letter 0, and F its image of the residue field F_(p^N). The Frobenius relation gives the image at letter s as β(.)^(p^s). Write Nu for the norm F→F_(p²). Taking the product over even and odd letters yields exactly, in the residue of the coefficient ring (N even, block exponent 1),
```
Mbar[i,j] * ( Nu(β(z0)) * Nu(β(z1))^p )^a .
```
Indeed the even exponents sum to S=(p^N−1)/(p²−1); the odd sum is pS. The expression is symbolic: for a unit test no p^N enumeration or even construction of S is needed. For positive a, this coefficient is a unit precisely when both scalars and the selected off-orbit matrix entry are nonzero in residue. If 0<r<k, both products with complementary projectors have positive rank because the residue basis changes are invertible. Thus each supplies some nonzero entry, and an invertible off-orbit matrix on a nonempty index set has some nonzero entry. This proves the existence of a unit **in the contribution of that edge** given the upstream edge record; summing incident edges may cancel. It proves no bound on the full operator's colength.

## Verification and next input

The alternating norm identity matched direct products for all 6,561 ordered pairs in F_81/F_9. The two-coordinate pure coefficient identity matched 8,192 exact binomial expansions modulo 11. Those are finite algebra fixtures, not a numeric replay for p=535919.

**Next mode of attack:** export one actual (x,b) from admissible data, its residue basis changes or just their two selected projected entries, and an off-orbit transition entry. For a unit check it suffices to verify all three are nonzero and tied to the same edge. For the actual residue value also need the residue embedding at letter 0 and the degree a (reduce a modulo p²−1 for the nonzero norm factor). This avoids the full cycle and dense representation. No actual edge record, uniform bound, Lean replay or independent RH proof is claimed.
