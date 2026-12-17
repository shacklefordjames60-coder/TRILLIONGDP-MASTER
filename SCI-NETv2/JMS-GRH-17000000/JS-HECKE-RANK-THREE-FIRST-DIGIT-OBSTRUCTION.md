# JShackleford CMIE: a first-digit obstruction in an admissible rank-three sector

The [near-top pivot certificate](JS-HECKE-RANK-THREE-NEAR-TOP-PIVOTS.md) can be strengthened by using another digit. This checkpoint proves that such a refinement is necessary to recover even one specific independent constraint: all first-digit targets miss a vector that a second-digit target detects. It does not prove that the first-digit rank estimate is insufficient by itself to reach the global threshold.

Take k=3, r=1, N=20, P=p a prime, q=P^20, n=P^5 and U=floor(n/(64P)). Use m_s=2U on even letters and m_s=n on odd letters. Let δ=m−a be the complement of a retained column in the [exact shear system](JS-HECKE-RANK-THREE-EXACT-SHEAR-SYSTEM.md). Choose δ_s=U on even letters and floor(n/2) on odd letters. Define δ' by adding P³ at letter 1 and subtracting P at letter 3, with other entries unchanged.

## Both columns are genuinely retained

At even letters the selected root exponent is U and the opposite exponent is n−2U. At odd letters the selected exponent is zero and the opposite exponent is δ_s or δ'_s. The same bounds hold after the block swap, since all the changed odd exponents and their complements lie in [n/4,3n/4]. Thus every selected exponent is at most n/(64P) and every opposite exponent is at least n/4. The cyclic defect formula then bounds every defect above by n/(64P)−n/(8(P−1))<0. Both columns survive the identity and swap constraints.

## First-digit targets cannot distinguish the columns

Their exact weights E(δ)=sum_s P^s δ_s agree, because P·P³−P³·P=0. Their digits modulo P also match. Every near-top target with complement d satisfying 0≤d_s<P gives the same coefficient on the two sign-rescaled columns by Lucas's theorem. Moreover the exact exponent classes agree, not just the weights modulo q−1. Both coefficients belong to the same actual equation whenever nonzero. Consequently the signed difference of the two columns satisfies all of these target equations, even before the equations are summed into weight-block moments.

## The first second-digit target separates them

Use d=P e_3. The relevant coefficients are binomial(δ_3,P) and binomial(δ'_3,P); their residues differ by 1 since δ'_3=δ_3−P. This is a real forbidden target. In fact, for every target with 0≤d_s≤P, at an even letter i the defect is at least

    2U−P−(n+P²)/(P²−1).

The bound follows by dropping the positive terms in the weighted sum and bounding the opposite exponents by n at even letters and P at odd letters; their respective cyclic weight sums divided by q−1 are 1/(P²−1) and P/(P²−1). At the actual cutoff h=1215N² for k=3,f=1 the displayed lower bound exceeds h, as checked by exact integer arithmetic for P=257 and P=2^61−1. The latter also satisfies both published size conditions at θ=1: n⁴=q and (60 ln q)^5<P², so (60 ln q)^5P³<n.

**Consequence:** in this sector the nonzero difference is invisible even to the whole first-digit family, but the next band detects it. The next pass can count carry moves like this to quantify the extra independent constraints the second band contributes. No uniform dimension estimate, Lean verification, or independent Riemann proof is claimed.
