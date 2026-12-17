# JShackleford CMIE: a second-digit carry family with exact rank P^9

This amplifies the [single missed constraint](JS-HECKE-RANK-THREE-FIRST-DIGIT-OBSTRUCTION.md). In the same admissible sector, the first-digit equations have rank 1 on a specific family of P^9 retained columns. Second-digit targets have full rank on that family. In particular they add at least P^9−1 independent constraints to the first-digit row space.

## Columns with identical weight and first digits

Keep k=3, r=1, P=p prime, N=20, q=P^20, n=P^5 and U=floor(n/(64P)). Start from the previous column δ, with even entries U and odd entries floor(n/2). For each odd s=1,3,…,17 independently choose t_s in {0,…,P−1}. Add t_s P³ to coordinate s and subtract t_s P from coordinate s+2. Contributions at a common coordinate are added. This keeps the exact weight E invariant, since P^s P³=P^(s+2) P. All low digits remain unchanged. All odd coordinates stay in [n/4,3n/4] for the parameter example below, since even the total positive increment at one coordinate is at most (P−1)P³ and the negative one at most (P−1)P. Thus the proof of retention under both identity and swap remains valid.

At each coordinate s+2 (s odd, 1≤s≤17) the second digit is the original second digit minus t_s modulo P: adding a multiple of P³ has no effect. This gives every second-digit tuple in the nine coordinates exactly once. All first-digit shear rows restrict to constant rows on the sign-rescaled columns by Lucas's theorem and equality of exact exponent classes. The all-top target supplies a nonzero row, so the restricted first-digit rank is exactly one.

## Full independence at the next digit

For a target with complement d, choose d_{s+2}=j_s P for the nine odd coordinates above, 0≤j_s<P, and zero elsewhere. Every such target is forbidden at the actual cutoff h=1215N². Indeed the stronger condition 0≤d_i≤P² gives, at an even letter, defect at least

    2U−P²−(n+P³)/(P²−1).

Its comparison with h holds by exact integer arithmetic at P=2^61−1 (also at P=257); the large prime satisfies both published degree conditions at θ=1, as in the preceding checkpoint. All these targets are valid exponent vectors because their nonzero complements occur only in the odd blocks of degree n.

For each target, only one reduced exponent class is needed on this family, since E(δ) is fixed. Its coefficients, up to a nonzero row sign, are the products of binomial(x_s,j_s) modulo P, with x_s the second digits. The one-coordinate matrix indexed by residues x_s,j_s is triangular with diagonal 1. Over all choices the evaluation matrix is its nine-fold tensor product, hence invertible. The restricted row-space rank is therefore P^9. Taking the difference with the first-digit restricted rank is a valid lower bound on the gain before restriction, since restriction maps the quotient onto the quotient of the images.

The exact replay checked the carry invariants on 300 sampled tuples at three small/large prime scales and checked the cutoff inequality separately; the cutoff inequality is not claimed at P=5. The rank proof uses the tensor product, not matrix enumeration.

**Limit:** this counts rank on a special family; it does not determine the normalized surviving dimension of the entire sector or establish a uniform Hecke bound. Next compare the carry-generated column families with generic columns to see how much of the actual defect space this method controls. No Lean verification or independent RH proof.
