# JShackleford CMIE: exact shear rank on a frozen neighboring pair

The [leftover-support obstruction](JS-HECKE-RANK-THREE-UNPIVOTED-COUNT-OBSTRUCTION.md) calls for actual mixing equations. This checkpoint proves full rank on every subfamily obtained by fixing the sector, the weight block and all complement coordinates outside a neighboring odd-to-even pair, on the obstruction family with the mild additional constraint m_s≥ceil(3n/P²) at its even position. This is a restricted rank certificate: it is not a full-operator bound.

Keep P=p=2^61−1, N=20, n=P^5, q=P^20 and h=486000. Fix odd j and its successor s (even), with cyclic indices. The complement δ=m−a satisfies 0≤m_s−δ_s≤floor(31n/(32P²)) in the obstruction family.

## A family of actual forbidden targets

For l=0,…,P³−1 use target complement d_s=0, d_j=P l, and d_i equal to the fixed δ_i outside the pair. These are valid: m_j=n−t_j≥n−31n/(32P)>P⁴, and d_j<P⁴. At letter s the distinguished exponent is m_s. The previous odd opposite exponent is d_j; its weight is P^19/(q−1)≤1/(P−1). The remaining weights sum to at most 1/[P(P−1)], and all remaining exponent differences are at least −n. Therefore the defect is bounded below by

    m_s − P^4/(P−1) − n/[P(P−1)] ≥ 3n/P² − 2n/[P(P−1)] > h.

The final inequality was checked at the stated prime by an exact integer comparison.

## Recover the entire restricted pair fiber

The total modular weight, after holding all other coordinates fixed and dividing by the unit P^j modulo q−1, fixes δ_j+Pδ_s modulo q−1. This also holds across the wrap from j=19 to s=0. Since the internal sum is less than 2n and q−1>2n, it fixes that sum as an integer. Hence floor(δ_j/P) varies by exactly the opposite change of δ_s. Any two such quotients differ in absolute value by less than P³, so they are distinct modulo P³.

As in the [exact shear system](JS-HECKE-RANK-THREE-EXACT-SHEAR-SYSTEM.md), extract the row in the appropriate parameter exponent class for the fixed weight block. On the restricted columns its entries, after the fixed sign normalization, are binomial(δ_j,P l): outside the pair d_i=δ_i and contributes 1, and at s the complement is zero. Lucas reduces the coefficient to binomial(floor(δ_j/P),l) modulo P. The full matrix of these binomials on quotient residues modulo P³ is triangular with diagonal 1. Because the selected residues are distinct, its restricted columns are independent. The argument also covers bins where exponent zero and positive multiples of q−1 produce distinct equations: summing those equations is enough for the stated row.

Small exact arithmetic replay checked 20,175 Lucas identities on P=3,5,7. No large matrix or Lean build was run.

**Next fastest step:** order the other coordinates so that these local pair certificates can be combined without cancellation between different fibers. Full rank on each separately does not by itself give rank on their union. The uniform Hecke estimate and independent RH proof remain open.
