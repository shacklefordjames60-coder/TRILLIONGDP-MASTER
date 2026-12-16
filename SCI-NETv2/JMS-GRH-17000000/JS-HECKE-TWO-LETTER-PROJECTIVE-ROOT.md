# JShackleford CMIE: projective root bound for a two-letter Frobenius cycle

2026-12-15 Eastern. This proves the exact least-height defect inequality for one root in the two-letter residue-field model, using factorization along a projective graph. It does not cover the long Frobenius cycles of the target Hecke operator, higher precision over a local ring, or RH.

## Setup

Take K of characteristic p containing F_q with q=P², P a power of p. Work in one fixed sector of root pair degrees (d_0,d_1) and other exponents. Each pair (X_s,Y_s) denotes the lower- and higher-height variables. Reanchor at the letter being tested. On the low-coordinate affine charts z_s=Y_s/X_s, the coupled root lowerings translate by (t,c t^P) for t∈F_q and c=±1 after normalizing the first coordinate. This is the standard/inverse-transpose residue action in root coordinates. The simultaneous Weyl substitution gives the infinity chart. Let m be the least total high-variable degree in the root orbit. For a nonzero least term z_0^a z_1^b at the origin, a+b=m.

For the original bihomogeneous form F, these orbit conditions say that F vanishes to order at least m at each of the q+1 rational points of the graph z_1=c z_0^P, including (∞,∞). At each affine point this follows by translating both coordinates to its chart origin; at infinity it follows by the Weyl substitution (nonzero coordinate scalings do not change order).

## Extract the graph multiplicity

The graph in P¹×P¹ is given by the bihomogeneous equation G=X_0^P Y_1−c Y_0^P X_1, of bidegree (P,1). It has order exactly 1 at every graph point: in the affine chart it is v−c u^P; at infinity it is u^P−c v. Write F=G^j H with G not dividing H. Restriction of H to the graph is nonzero: on the affine chart this is the polynomial remainder after division by the monic linear relation z_1−c z_0^P, and homogenization adds only powers of X_0 and X_1, neither divisible by G. In either chart, order of a product is additive because its lowest homogeneous terms multiply nontrivially in a polynomial ring over a field. Hence H vanishes to order at least m−j at each point of the graph, and its restriction does too. The restriction is a nonzero homogeneous binary form of degree D−2Pj, where D=d_0+P d_1. The degree loses 2P per graph factor since (P,1) restricts to degree 2P.

The initial term of G at the affine origin is z_1, since P>1. Thus every degree-m monomial of F is divisible by z_1^j, and j≤b≤m. Counting zeros on P¹(F_q) with multiplicity gives
```
D−2Pj ≥ (q+1)(m−j).
```
This counts infinity as well as the finite points. Consequently
```
D ≥ (q+1)m−(P−1)^2 j ≥ (q+1)a+2P b.
```
This is exactly the required root/anchor inequality, including the weighted contribution missing from the preceding affine-jet estimate. Reanchoring gives the same argument at the other letter.

An exact sharpness family in the graph-vanishing model: multiply G^b by the a-th power of Y_0^q X_0−Y_0 X_0^q. The latter binary form has simple zeros at all q+1 rational points, including infinity. The product has initial monomial proportional to z_0^a z_1^b and D=(q+1)a+2P b. This illustration does not assert any new actual Hecke witness.

**Faster-path decision:** do not count individual root flags in the two-letter case; extract the graph multiplicity and count q+1 zeros at once. In a longer cycle the Frobenius graph has several defining equations rather than one. This proof cannot simply factor one equation at a time: the leading pieces may cancel or mix among the normal directions. Next investigate the filtration by vanishing order along the graph and whether its graded pieces preserve enough of the selected monomial to prove the full weighted cost. Do not replace the published general root lemma with this special case.

References: [upstream characteristic-p root lemma](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/RootLemma.lean#L1051-L1069), [previous CMIE affine-jet checkpoint](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/df33ac515aabe31fd63eba3ec4b41b3ecff7137b/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-ROOT-JET-BOUND.md). No Lean run claimed.
