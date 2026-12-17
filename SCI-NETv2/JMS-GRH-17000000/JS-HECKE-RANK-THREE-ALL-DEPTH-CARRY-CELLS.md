# JShackleford CMIE: carry cells for the complete rank-three depth sum

The [one-digit block](JS-HECKE-RANK-THREE-DEPTH-DIGIT-SUM.md) can be extended to all ten depths in a fixed outside-degree sector without producing a number of cells that grows with P. This reformulates the previous upper sum; it does not evaluate or bound it by the target.

Use N=20, n=P^5, w=P^19, and the margin M_j=B_i−hV in [the sectorwise bound](JS-HECKE-RANK-THREE-SECOND-INCIDENCE-SECTOR-SUM.md). The allowable depths satisfy 0≤e_l≤P^4. The coefficient of e_l in M_j/w is signed, negative on the edge endpoints, positive elsewhere. As l varies its absolute values are P and P^(−a) for a∈{1,3,…,17}. For the slope P keep the whole term in the integer part. For a reciprocal slope write
```
e_l/P^a = floor(e_l/P^a) + (e_l mod P^a)/P^a.
```
Write e_l using five base-P digits (the top digit only accounts for the possible endpoint P^4). Both terms on the right are then linear in these digits at fixed P. Write the constant term of M_j/w as an integer plus a number in [0,1).

After summing the integer parts into A_j, the remaining affine rational part F_j lies strictly between −9 and 10, since only nine signed fractional terms remain. Therefore ceil(M_j/w)=A_j+c_j, with the integer c_j in {−8,…,10}, selected by c_j−1<F_j≤c_j. Multiply through by P^19 to make these linear inequalities integral, including converting the strict lower comparison to an integer lower bound. Split each cell once per edge at A_j+c_j=0 to make d_j=max(0,A_j+c_j) affine. Finally impose R_j=D_j−P²d_j−d_{j−2}≥0 for every j; points outside this region contribute zero. Depth limits and the earlier forced first-contraction depths are also linear inequalities in the digits.

This expresses the complete fixed-sector contraction upper sum as sums of degree-at-most-ten polynomials over bounded integer polyhedra, each given by explicit linear inequalities. Both the dimension (at most 50) and the crude bound 38^10 on the number of cells are independent of P. This is not a claim the crude partition is efficient or that its sums already meet the target. Empty cells can be ignored. The same construction only addresses the fixed rank-three model, not the full arithmetic lattice.

Verification: 16,000 exact combined carry checks agreed with a direct ceiling in small-prime model sectors. The isolated single-depth digit identity separately matched 1,597,320 divisions. These tests verify the algebraic encoding, not the desired Hecke estimate.

**Next mode of attack:** prune cells using bounds before summing, or construct a global majorant directly from the affine constraints. The uniform Hecke bound and independent RH proof remain open.
