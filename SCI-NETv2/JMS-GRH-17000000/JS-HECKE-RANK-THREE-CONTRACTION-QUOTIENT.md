# JShackleford CMIE: exact contraction quotient and a support window

This follows the [pair-invariant sum](JS-HECKE-RANK-THREE-INVARIANT-SUM.md). It gives exact coordinates for the first piece outside the invariant multiples and cuts its allowed range without building the shear matrix.

For an odd-to-even pair use the previous variables (u,v) and (X,Y), the contraction I=Xu^P+Yv^P, even block degree a and odd block degree b. On the bidegree (a,b) forms let
```
rho(F)=F(v^P,−u^P,u,v).
```
Its kernel consists exactly of the multiples of I. Indeed after inverting v, homogeneity in X,Y shows that vanishing at this substitution is equivalent to vanishing at Y=−Xu^P/v^P. Division in Y then gives divisibility by I in the localization. The original polynomial I is primitive and prime: over the fraction field of the odd variables it is linear, and its two coefficients have gcd 1. Since v is not a multiple of I, the divisibility holds before localization. In bidegree (a,b), the kernel dimension is a max(0,b−P+1).

The quotient is the image of rho. Its monomial exponents in u are the union of the intervals [Pk,Pk+b] for 0≤k≤a. In particular the image is the full binary form space of degree Pa+b for b≥P−1, and otherwise the intervals are disjoint. The resulting dimension formula (a+1)(b+1)−a max(0,b−P+1) was replayed on 11,592 exact cases. Taking the tensor product of these maps across pairs gives a quotient whose kernel is the sum of all pair-contraction multiples. The map is equivariant up to a determinant character: with J the two-by-two alternating matrix, one uses G^T J = det(G) J G^(-1), and raises the adjacent odd matrix to P. Thus the quotient respects the Levi action.

## Restrict the quotient exponents for a compatible form

Write y for the distinguished even exponent and z for the preceding odd opposite exponent in a monomial. Its image under rho has u exponent Pa+W, where W=z−P y. Write V=q−1, w=P^(N−1), S=V/(P−1). The even defect is at least
```
−y/V − w W/V − n(S−w)/V.
```
This follows by isolating the preceding letter's term and lower-bounding every remaining difference by −n. Consequently at cutoff h any monomial surviving the identity has W≥−C, where
```
C = floor((hV+a+n(S−w))/w).
```
The swap sends W to b−Pa−W. Since compatible forms also pass the swap, it follows that W≤b−Pa+C. The quotient u exponents are therefore supported inside [Pa−C,b+C], intersected with the actual quotient image. This holds in each pair for the product quotient: image coefficients cannot appear at exponents that were absent from all monomials of the input.

**Proof boundary:** this bounds the image of the compatible space under the first quotient, not its intersection with the kernel. The next shorter route is to repeat the support-window argument on each successive contraction layer and count those layers separately. No uniform Hecke bound or independent RH proof yet.
