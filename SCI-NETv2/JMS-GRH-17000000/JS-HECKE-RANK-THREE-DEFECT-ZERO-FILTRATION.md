# JShackleford CMIE: contraction powers preserve the entire defect grading

This extends the [contraction quotient](JS-HECKE-RANK-THREE-CONTRACTION-QUOTIENT.md) from its first layer to every power of a pair contraction. The key point is stronger than a rounding or support-window estimate: the two terms of a pair contraction have defect exactly zero at **every** letter.

Use the rank-three boundary root and q=P^N, V=q−1. At an even i write the distinguished exponent as y_i and the outside degree as t_i. At an odd j the distinguished exponent is t_j and the opposite exponent is z_j. In a neighboring odd-to-even pair j,s write W_s=z_j−P y_s. Set w_ij=P^((j−i) mod N). Because s=j+1, one has
```
V [i=s] + w_is − P w_ij = 0
```
including at i=s, where the wrapped exponent contributes q. Thus the exact defect reduces to
```
V defect_i = V [i odd] t_i
             + sum_{j odd, s=j+1} [w_ij (t_j−W_s) − w_is t_s].
```
All dependence on individual inside exponents is through the pair values W_s. Exact integer replay checked 550 wrap identities and 7,500 defect rewrites.

For I_j=Xu^P+Yv^P, either term has zero outside degrees and W_s=0 in every pair. Thus I_j has defect multidegree zero. Multiplication by I_j^k preserves every defect component and is injective on each, since the polynomial ring is a domain. In particular it neither creates nor erases any nonzero defect component. This remains true after any Levi translate because I_j is invariant.

Let S(a,b) denote the compatible forms with a,b the internal degrees in the chosen pair, keeping all outside and other internal degrees fixed. In the corresponding polynomial space A(a,b) one has the exact identification
```
S(a,b) intersect I_j^k A(a−k,b−Pk)
    = I_j^k S(a−k,b−Pk).
```
This is a divisibility filtration, not an assumption that its quotient images are surjective. The quotient substitution from the previous checkpoint records W_s exactly as the exponent of u minus P times the residual even degree. Thus the same defect test in the displayed formula applies at every depth, with no accumulated error or cutoff loss.

**Next fastest route:** bound the images in the successive contraction quotients using the exact region in the W variables and the quotient Levi action. Simply counting the quotient monomials in that region would still ignore Levi mixing. No uniform Hecke bound or independent RH proof yet.
