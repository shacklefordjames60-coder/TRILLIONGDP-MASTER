# JShackleford CMIE: a second incidence factor after the first contraction quotient

The [forced-depth sum](JS-HECKE-RANK-THREE-FORCED-DEPTH-SUM.md) needs a new constraint. Here a simultaneous forbidden corner in two *quotient* pairs forces a new polynomial factor relating those pairs. This is an actual Levi constraint on the quotient image in an admissible rank-three sector, not an extra support count.

Use the usual P=p=2^61−1, N=20, n=P^5, q=P^20 and h=486000. In all even letters take internal degree A=floor(n/P²)+floor(n/(2P³)), and in all odd letters take outside degree 1, hence internal odd degree b=n−1. In each pair the first contraction quotient has binary degree D=PA+b in its odd-letter variables. A is below the preceding forced-depth threshold K. Use odd letters j=19 and k=1, related by the P² Frobenius across the cyclic wrap.

## A joint corner is forbidden

By the [exact defect rewrite](JS-HECKE-RANK-THREE-DEFECT-ZERO-FILTRATION.md), the quotient exponent E_j of u_j corresponds to W_(j+1)=E_j−PA. At the even letter i=2, to lower-bound the defect when E_j=E_k=0, set W=−PA in these two slots and set W=b at each other odd slot, its maximum possible value. The latter substitutions minimize the defect. Exact integer comparison with h(q−1) in the defect numerator gives a strict excess. Doing the same minimum calculation with only one of these two corners fixed does not give a strict excess at this letter. This check concerns that defect minimum only, not membership of any chosen monomial in the full compatible space.

Therefore the first quotient image of every compatible Levi translate has zero coefficient for the joint corner, as a polynomial in all other variables. Equivalently it vanishes if both projective points in slots j,k are set to (0:1).

## Use the finite projective orbit

The quotient action of the two-row block is equivariant up to determinant characters, and the two odd matrices are related by P²-power Frobenius, including the cyclic wrap. The orbit of the joint corner thus includes every residue-field pair of projective points (x,x^(P²)). Other slots may transform too, but vanishing there is a coefficient identity, preserved by their invertible substitutions.

Substitute (u_k,v_k)=(u_j^(P²),v_j^(P²)) in a compatible quotient polynomial. This yields a homogeneous polynomial of degree (1+P²)D in u_j,v_j, with polynomial coefficients in the other slots. It vanishes at all q+1 projective residue points. The distinct linear equations of those points divide the polynomial, and the exact comparison (1+P²)D<q+1 forces it to be identically zero.

It follows that the original quotient polynomial is divisible by
```
u_k v_j^(P²) − v_k u_j^(P²).
```
Indeed, localizing at v_j turns vanishing on the graph into divisibility by this primitive linear relation in the k variables, as in the first quotient; primeness removes the localization. This is a second incidence factor, now of bidegree (P²,1) in the j,k slots, not one of the original odd-to-even contractions.

**Next mode of attack:** find a degree region where this and its cyclic relatives can be forced simultaneously, then sum the residual dimensions. This single sector result does not bound all layers, establish a uniform estimate, or give an independent RH proof.
