# JShackleford CMIE: triangular assembly of neighboring-pair fibers

The [frozen-pair certificate](JS-HECKE-RANK-THREE-FROZEN-PAIR-RANK.md) gives full column rank within one fiber. This checkpoint proves that the rows can be combined across all fibers of a chosen neighboring pair. At the fixed rank-three example they give full column rank on all but less than 10^-180 of the particular [leftover support family](JS-HECKE-RANK-THREE-UNPIVOTED-COUNT-OBSTRUCTION.md), when restricted to that family. This does not certify the rank of the residual system on the entire sector after combining with the old rows.

## Assemble within a sector and weight block

Fix a qualifying odd-to-even pair j,s with m_s≥3P³. Group columns by the outside-pair complement vector u. On each such fiber choose as many rows from the frozen-pair construction as there are columns, with an invertible diagonal minor. Their target complements outside the pair are exactly u. A row's entry at another column is zero unless the column's complement is componentwise at least the target complement. In particular it is zero on any outside-pair fiber v unless v≥u. Order the fibers by any linear extension of that partial order. The selected square minor is block upper triangular, with the invertible fiber minors on the diagonal. Thus the combined rows have full column rank. The equations belonging to a weight block have disjoint column support from the other weight blocks, and different sectors are independent by the Levi action.

## Count the portion covered

Use the same three bands for the odd opposite exponent z and the same lower even block degree 2P³ as in the obstruction family. In each pair the only change is to raise this lower value to 3P³. The exact one-pair count of degree and z choices changes by a factor greater than 1−10^-18 at P=2^61−1; the choices for the odd outside degree and even selected exponent cancel in the ratio. The comparison uses the exact integer endpoints in all three bands.

In a sector with at least one qualifying pair, choose any one and apply the triangular assembly to that sector. A column is excluded from this argument only if **all ten** independent pairs are below threshold. Its fraction in the obstruction family is therefore less than (10^-18)^10=10^-180.

**Proof boundary:** these pivot rows can still have entries in columns *outside* the obstruction family. Also, independence of the new rows on this family and independence of the old rows on a different set do not by themselves prove the sum of those ranks. The next step is to track the terms introduced when using the old pivots to eliminate entries in the new rows, or find a common ordering that makes that unnecessary. No Lean certification or independent RH proof.
