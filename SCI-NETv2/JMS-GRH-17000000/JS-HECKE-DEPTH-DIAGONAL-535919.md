# JShackleford CMIE — sparse depth coefficients at 535,919

**Scope:** exact symbolic coefficients of the depth-diagonal factor of the published Hecke edge operator, at the exceptional-prime family in [the preceding checkpoint](JS-EXCEPTIONAL-PRIME-535919.md). Not coefficients of the full edge matrix or a replay of the uniform estimate.

Let N=2^s 3^c be the orbit length and a the degree at each letter. The Frobenius cycle alternates parity, so there are N/2 letters of each parity. Write r_h=ceil(log_p m) for the Hecke block size, so coordinates 0 and r_h are on opposite sides of the block cut for an admissible instance (0<r_h<k). The [deep indicator](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/TwistingData.lean#L146-L155) selects coordinates b≥r_h on even letters and b<r_h on odd letters. Pick one pure power per letter. The diagonal coefficients are:

| Pure power placement | Total deep degree | Exact coefficient |
| --- | ---: | ---: |
| Coordinate 0 on every letter | aN/2 | 535919^(aN/2) |
| Coordinate r_h on even letters, 0 on odd | aN | 535919^(aN) |
| Coordinate 0 on even letters, r_h on odd | 0 | 1 |

The calculation counts parity classes, not orbit entries. As an independent check of the depth-factor arithmetic, replacing the block scaling with its normalized local form puts p on exactly the deep coordinates and 1 on the others. Applying the diagonal action to a degree-a pure power gives p^a or 1, respectively; taking the product over the two parity classes yields the same exponents. These coefficients can be represented as base/exponent pairs and evaluated modulo a specified p-power without materializing the large numbers.

**Remaining gap:** [the full edge formula](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/HeckeEdges.lean#L822-L845) sandwiches this diagonal action between the two edge basis changes and multiplies by the complementary transition coefficient. The identity parahoric coset alone does not set the origin transport or complementary transition to the identity. Without actual representatives or a justified normalization of the same edge, the entries above cannot be substituted for a full-matrix coefficient. This checkpoint does not assert that any resulting full coefficient is a unit, or establish a new Hecke bound.
