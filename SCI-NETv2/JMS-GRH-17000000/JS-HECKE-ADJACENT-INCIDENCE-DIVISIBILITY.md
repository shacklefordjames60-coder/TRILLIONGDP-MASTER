# JShackleford CMIE: adjacent-letter incidence divisibility

This extends the [whole-sector vanishing test](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/cbd77e5e761c8535de708875988ff0e6e799595d/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-SECTOR-VANISHING-PROJECTION.md). Rather than discard a surviving sector on a stronger unsupported assumption, the test proves a specific polynomial factor when a two-letter projection is forbidden.

## Cross-defect trigger

Work in the residue-field model, with q=P^N, an even cyclic length N, and the usual alternating transpose/inverse action. Fix letter i, its preceding letter j=i−1 cyclically, and the Levi block B distinguished at i. This is the other block at j. Assume its rank d is at least 2. Let x be its variables at j and y its variables at i. Write f for a homogeneous block-total sector of bidegrees A=D_j and B_i=M_i in these two sets of variables; other variables are coefficient variables.

Extract the whole degree at i onto the distinguished boundary row of this block, and the whole degree at j onto a different row within the same block. For every resulting monomial, the boundary contribution of this block at j is zero, and its contribution at i is M_i. Using the cross-defect formula, the numerator of the defect at i is at least
```
q M_i − sum_{s != j} w_{is} D_s,    w_{is} = P^((s-i) mod N).
```
If that exceeds (q−1)H, the extraction vanishes in every Levi translate of f in S_H.

## What the forbidden projection forces

Evaluation after this extraction ranges over all pairs of nonzero vectors (x,y) in F_q^d with
```
F(x,y) = sum_l x_l^P y_l = 0.
```
Indeed, after raising the earlier point componentwise to P, the two letters give mutually dual actions by the same general linear group. The initial choices are distinct coordinate vectors, hence orthogonal; the group is transitive on nonzero orthogonal vector–covector pairs, by extending a vector in the kernel of the covector to a basis of that kernel and then the whole space. Relative Frobenius is bijective over F_q, including across the cyclic wrap. The action on every other variable set is invertible for each group element and commutes with the two extractions; it therefore does not affect the asserted vanishing of the coefficient polynomial. This argument does not claim evaluation at arbitrary pairs.

If A+P B_i<q and B_i<q, the resulting vanishing implies F divides f. To see this coefficientwise, work on the chart x_1=1 and substitute y_1=−sum_(l>1) x_l^P y_l. Each remaining x-coordinate degree is at most A+P B_i, and each remaining y-coordinate degree at most B_i. The substituted polynomial vanishes on the entire finite grid: the missing y=0 cases vanish by homogeneity if B_i>0; if B_i=0, for each x there is a nonzero orthogonal y and the value does not depend on which is chosen. Interpolation therefore gives a polynomial identity on the chart. Homogeneity in x extends the identity to the localization where x_1 is invertible. In the unlocalized polynomial ring F is primitive and irreducible (linear in y with coefficient gcd 1), and is not a factor of x_1, so it divides f there as well. In particular f must vanish if A<P or B_i=0. Otherwise its available bidegrees for a quotient are (A−P,B_i−1).

The shortest use of this test is to reduce the dimension of a surviving sector by charging the cost of a forced factor, rather than calculating entries of the full shear closure. A small exact check over F_16 with P=2, d=2 and bidegree (2,1) gave rank 5 on 256 affine-chart evaluations in the 6-dimensional coefficient space, with the predicted incidence polynomial spanning the kernel. This is not a check of the uniform combined estimate. Next: determine how many such factors the actual sectors force, and whether their joint degree cost meets the required Hecke dimension budget. No independent Riemann proof or certification follows.
