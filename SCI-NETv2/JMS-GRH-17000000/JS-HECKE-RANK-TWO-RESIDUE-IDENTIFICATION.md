# JShackleford CMIE: identify the rank-two Hecke residue space

**Status:** source-aligned mathematical derivation, not Lean-typechecked. It supplies the rank-two residue-count premise subject to the explicit scalar cube inequality. It does not prove a uniform higher-rank or global Hecke estimate.

Use the definitions in [TwistingData.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/TwistingData.lean#L121-L187) and the target counting premise in [ElementaryDivisorTheorem.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean#L700-L718). Put (k=2,r=1,a=0,a'=1), and let (h) be the actual defect cutoff supplied there. Work over the residue coefficient field (K). Write (J=mathbb Z/Nmathbb Z), (P=T.P), (q=P^N), (S_0=(q-1)/(P-1)).

## 1. Why the space is a coordinate subspace in rank two

The two blocks are singletons, so the Levi matrices are diagonal. In each letter the matrix used by the representation is either the entrywise image of the diagonal matrix or the entrywise image of its inverse transpose, again diagonal. Its symmetric power acts diagonally on the degree-(n) monomial basis. The tensor product over the letters acts diagonally on the full exponent basis. Therefore, a coefficient vector that vanishes on all forbidden exponents still vanishes there under every Levi translate. Conversely, the identity is in the Levi and its translate has the original coefficients, so membership forces every forbidden coefficient to vanish. This identifies the residue space with the space of functions on the allowed exponents (restrict to those coordinates, with inverse given by extension by zero). Its dimension is exactly their count.

## 2. Compute the allowed exponents from the source formula

For each letter (s) let (y_s) be the exponent on the variable named by `rootVar a a' s`. The exponent on the other variable is (n-y_s). This is a bijection between the full exponent set and ({0,ldots,n}^{J}). Write (d=(s-i)mod N), with representative from 0 through (N-1). In the defining numerator of `defectWeight`, the power on the selected variable is (P^{1+((s-1-i)mod N)}). It equals (P^d) if (s
e i), and equals (q) rather than 1 if (s=i). The power on the other variable is always (P^d). Thus the defect at letter (i) is exactly

    y_i + (sum_s P^((s-i) mod N) (2y_s - n))/(q-1).

The power sum is (S_0), so defect at most (h) at every letter is equivalent to precisely the system in the [rank-two cube certificate](JS-HECKE-RANK-TWO-CUBE-CERTIFICATE.md). In particular, the original definition's strict forbidden inequality becomes a non-strict inequality on allowed coefficients.

## 3. Parahoric index and actual scalar premise

Reduction from `GL_2(W)` to `GL_2(k_W)`, where (k_W) is the residue field of (W), is surjective: lift all entries of an invertible residue matrix, and the lifted determinant is a unit. The rank-two parahoric is the preimage of the lower triangular subgroup, the stabilizer of the second coordinate line. The quotient has ((q^2-1)/(q-1)=q+1) elements, by counting lines in the two-dimensional vector space over (k_W); the pinned source identifies (|k_W|=q). The full exponent space has ((n+1)^N) basis vectors. Therefore, with (M=lfloor(n+h(P-1))S_0/(q+1)floor), the exact sufficient hypothesis for the rank-two edge-witness count is

    v(q+1)(M+1)^N <= (v+u)(n+1)^N,  θ=u/v, v>0.

No volume comparison or flag packing enters this derivation. There is also no need to prove an exact index in a formal port: the upper bound (q+1) suffices and can use the upstream rank-two flag estimate.

## Verification and next step

Exact integer spot checks over 108 parameter families (P in {5,7,11}, N in {2,4}, 0<=n<=5, h in {0,1,3}) checked 21,294 exponent vectors, including 83,538 comparisons of the direct source numerator with the rewritten numerator. Every family agreed on the allowed count and satisfied the cube bound. These checks corroborate the derivation; they are not a formal proof run on the residue-field representation.

The quickest useful next step is to encode the coordinate restriction as a Lean linear equivalence (or just an injection for the dimension bound) and plug it into the rank-two edge-witness candidate with the scalar test stated explicitly. To go beyond rank two, one needs a substitute for the rank-two diagonal argument: larger Levi blocks can mix monomials. The global signed arithmetic estimate and independent RH proof remain open.
