# JShackleford CMIE: opposite-parity incidence frame restriction

This gives a joint sector constraint for several earlier letters of parity opposite to i, in the same Levi block as the distinguished coordinate at i. It complements the [same-parity projection](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/638fd55b70a7037c3d145ff16b43861f49c944d8/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-INDEPENDENT-FRAME-PROJECTION.md). It does not establish the uniform dimension budget.

Let the block rank be d and the selected opposite-parity letters form a nonempty set J of size at most d−1. Put d_s=(i−s) mod N in {1,...,N−1}, A_s=D_s, and M=M_i. Denote the selected vectors by x_s and the vector at i by y. Use full-degree projections onto the distinguished boundary at i and onto distinct nonboundary rows for the x_s. The projection is forbidden if qM − sum_(s notin J) w_{is}D_s > (q−1)H. Suppose sum_(s in J) A_s ≤ q−2.

## The joint incidence condition

After transporting the finite-field x_s to letter i by the componentwise P^{d_s} powers, the evaluation orbit consists of y≠0 and independent x_s^{[P^{d_s}]} in the hyperplane orthogonal to y. Indeed these are the standard and dual vectors in one GL action; the ordered nonboundary coordinate vectors are an independent frame in the hyperplane of the boundary vector. Any such frame extends to a basis of that hyperplane and then the whole space. Undo other letter substitutions as before. At fixed y, each x_s ranges over a linear hyperplane before the power map, because the equation sum_l x_{s,l}^{P^{d_s}} y_l=0 is a power of a linear equation over the finite field. Normalization bijects each of these hyperplanes with the common one. Independent frames have density greater than (q−2)/q in the product, by the same frame count in dimension d−1. The restricted polynomial in the raw x_s has total degree at most sum A_s. The grid root bound therefore forces vanishing on the entire product, not only the independent frames, for each y≠0.

Put D=max d_s. On the chart y_1=1, take y_l=v_l^{P^D} and eliminate x_{s,1} by
```
x_{s,1} = −sum_(l>1) x_{s,l} v_l^{P^(D−d_s)}.
```
All finite-field v and remaining x coordinates now give joint incidence points. If
```
M P^D + sum_s A_s P^(D−d_s) < q,
```
the substituted polynomial has each v degree below q, and the remaining x degrees are below q by the earlier hypothesis. Interpolation proves the chart restriction vanishes identically. The dimension cost is at least the number of monomials with x_{s,1} absent at all selected letters: those restrict injectively, since distinct remaining x monomials and distinct y monomials on the chart stay distinct after raising v to P^D. The coefficient space in unselected variables simply multiplies this rank lower bound.

## When the restriction kills the whole sector

An additional sufficient condition is sum_s A_s/P^{d_s}<1. In this case all v exponents contributed by rewriting the x variables are strictly less than P^D in each coordinate. Expanding in ordinary y monomials after y_1=1, reduction of v exponents modulo P^D separates their images by quotient in each coordinate. For a fixed y monomial the x substitution is injective: over the rational function field of the uneliminated x variables, the P^{d_s}-th powers of the substituted x_{s,1} are independent linear forms in the algebraically independent v_l^{P^D}. Their generic coefficient matrix with entries x_{s,l}^{P^{d_s}} has full row rank (specialize to a coordinate matrix). Thus the substituted x_{s,1} are algebraically independent over that field. Each x coefficient must be zero. This kills the sector under the stated additional degree restriction rather than requiring a count of the kernel.

An exact chart expansion over characteristic two, with P=2, q=16, d=3, gaps 1 and 3, M=1 and both A_s=1, gave rank 27 in a 27-dimensional monomial space. The interpolation inequality is 8+4+1<16 and the separation threshold is 1/2+1/8<1. The example verifies the restriction algebra, not an actual sector meeting the forbidden-output inequality at those small degrees. Next: identify admissible Hecke sectors that satisfy both degree and defect conditions, and bound what survives elsewhere. No independent Riemann proof or certification follows.
