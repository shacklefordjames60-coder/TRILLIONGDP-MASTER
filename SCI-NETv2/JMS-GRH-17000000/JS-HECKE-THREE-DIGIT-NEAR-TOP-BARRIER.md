# JShackleford CMIE: three near-top digits are not enough in rank three

The [second-digit carry certificate](JS-HECKE-RANK-THREE-SECOND-DIGIT-CARRY-RANK.md) finds many real equations. This checkpoint shows a limitation: in an admissible rank-three example, even retaining **every** near-top shear equation whose target complement has its first three digits only does not force the required dimension bound. This does not contradict the full Hecke estimate.

Put k=3, r=1, N=20, P=p=2^61−1, q=P^20, n=P^5, U=floor(n/(64P)) and theta=1. Here n^4=q and the [published lower degree condition](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean#L375-L390) holds since (60 ln q)^5 < 73,200^5 < P².

## Many sectors retain many monomials after the two support tests

For each even letter choose the two-row-block degree in [U,2U]; for each odd letter choose instead the degree outside the block in [U,2U]. These give (U+1)^20 independent sectors. At even letters take any degree split inside the two-row block; there are at least U+1 choices. At odd letters take the exponent on the first row inside the block in [ceil(n/4),floor(n/2)]; there are at least n/8 choices, and the other inside exponent is at least n/4. After either the identity or the block swap, at every letter the selected root exponent is at most 2U and the opposite one at least n/4. Hence their difference is at most −n/8, and every boundary defect is at most n/(32P)−n/(8(P−1))<0. All these columns survive either support test, regardless of the nonnegative cutoff.

Thus each selected sector has a retained coordinate subspace of dimension at least (U+1)^10(n/8)^10 ≥ P^90/512^10.

## Bound the strongest three-digit rectangle by its number of equations

For target b write d=m−b. The near-top rectangle consists of 0≤d_s<P³ at every letter. There are at most P^60 such targets in a sector. Even using all q possible equations per target from the [exact shear system](JS-HECKE-RANK-THREE-EXACT-SHEAR-SYSTEM.md) gives rank at most P^80, no matter how much mixing they capture. This is still less than half the number of retained columns just exhibited. The surviving dimension after imposing these and the two support tests is therefore at least

    (P^4/64)^20 · P^90/(2·512^10).

The parahoric index is at least q² and the full exponent count is binomial(n+2,2)^20 ≤ (2n²)^20. The normalized surviving dimension is consequently at least P^10/2^231 > 2^369, rather than at most 1+theta=2. Integer arithmetic with the exact finite sector and column counts independently verifies the same strict comparison.

**Research decision:** stop trying to establish the all-scale estimate by adding a few low digit bands adjacent to the top. Even perfect independence throughout three such bands cannot suffice. The shortest next route is to compress constraints at targets spread across the full range, for example by finding pivots with widely separated high digits. This is a failure of a restricted method, not a lower bound on the full defect space or an independent Riemann proof.
