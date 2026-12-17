# JShackleford CMIE: near-top pivots for the rank-three shear system

This gives an explicit lower bound on the number of independent equations in the [exact rank-three system](JS-HECKE-RANK-THREE-EXACT-SHEAR-SYSTEM.md). It uses the forbidden targets nearest the top without assembling the full system.

Fix a sector, with degree vector m, residue field size q=P^N of characteristic p, and retained columns a (both a and m−a are allowed). Put δ=m−a, E(δ)=sum_s P^s δ_s, and group columns by E(δ) modulo q−1. Use G_δ equal to F_a times the product of the parity signs to powers δ_s. This column rescaling is invertible.

## Separate weight blocks and extract near-top moments

A forbidden target b=m−d contributes at column δ only if δ≥d, with coefficient equal, up to a sign common to the row, to

    product_s binomial(δ_s,d_s),

and with parameter exponent E(δ)−E(d). Each reduced exponent class therefore supports columns in just one weight block. Within a block λ, sum all its equations contributed by this target. This remains valid if the e=0 function is separate from positive multiples of q−1. The resulting row is exactly the displayed product on all columns of that block, interpreting binomial(δ_s,d_s) as zero for d_s>δ_s. Thus ordinary binomial evaluation rows lie inside the actual row span; no converse is needed for the lower bound.

## Certified rank per block, without a shear matrix

Take a letter i. If all targets m−j e_i for 0≤j≤L are actual forbidden targets and L<p, the row span of every block contains the evaluations of binomial(x,j) on x=δ_i modulo p. These polynomials have degrees 0,…,L and nonzero leading coefficients 1/j!, so their evaluation matrix has rank exactly min(L+1, number of distinct δ_i mod p in that block). Different blocks have disjoint column supports, so their lower bounds add.

A stronger digit statement holds if all targets m−j e_i for 0≤j<p^b are forbidden. Lucas's theorem makes the entries depend just on δ_i mod p^b. The square matrix of binomial(x,j) modulo p for residues x,j=0,…,p^b−1 is lower triangular with diagonal 1. Restricting to the distinct digits actually present therefore gives rank exactly the number of distinct δ_i modulo p^b. The same argument with a rectangular collection of forbidden d and the tensor product of the triangular matrices yields rank equal to the number of distinct residue tuples present, even if those tuples do not form a rectangular grid.

Exact modular tests: 2,808 one-digit rank cases (229,770 entries) agreed with Gaussian elimination. Another 34,370 multi-digit pairs checked that changing the higher digits left the entries invariant, with the claimed triangularity and unit diagonal. These are algebra replays, not a Lean verification or a genuine Hecke dimension estimate.

**Next shortest test:** compare the digit-pattern pivot count with the required rank on the dominant sectors. If the number of digits near the forbidden corner is too small, this certificate quantifies the remaining gap before any large matrix is built. No all-scale bound or independent RH proof follows.
