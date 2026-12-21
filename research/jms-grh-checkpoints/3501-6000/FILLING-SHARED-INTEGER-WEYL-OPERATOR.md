# One shared integer Weyl operator for all blocks of a fixed lift index

In [GluingMaps.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/OneLift/ComparisonOperator/GluingMaps.lean#L71-L98), every tuple block at fixed j is the same SecondFactorFormValues space with the same Weyl Gram metric Q in its standard coordinates. The class representative appears in the arithmetic gauge, not as an extra weight in the standard tuple metric. The metric uses the untwisted diagram, and hence the standard Q is also shared across twists for that j.

[The source frame lemma and construction](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/OneLift/LiftVolumeHeight.lean#L294-L331) give integer vectors for the frame before rational movement. For their coordinate matrix F, the tight-frame condition reads F F^T Q = hk² I. Consequently
```
R = hk² Q^(-1) = F F^T
```
is an integer matrix, even at primes where det Q is a nonunit. Its defining certificate is the exact integer equation Q R = hk² I; the source positive definiteness of Q gives uniqueness. One can certify a candidate R from that equation without enumerating F. Thereafter the previously contracted source block formula becomes
```
H U Y = n_Aut ∑_b E_b R W_b.
```
No separate inverse or metric solve for each block or each twist is needed in **the same standard coordinates**, and there is no per-block division by det Q. At other bases include the exact verified changes of coordinates, particularly at a split pair; do not assume those changes are integral. Different j may have different metrics. Having a shared integral middle matrix does not independently certify integrality of E_b or W_b.

If computing R only modulo p^C at a rational prime with s=v_p(det Q), a congruence Q R'=hk² I modulo p^(C+s) guarantees the correct reduction of R' modulo p^C: multiply by adj(Q) and account for s. A congruence only modulo p^C does not generally determine R when Q is singular modulo p. Keep phase-sensitive and other pairing data in their fixed source bases.

Exact non-diagonal model: Q=U^T diag(a²,b²)U with U=[[1,t],[0,1]], hk=ab, and F=U^(-1)diag(hk/a,hk/b). For a,b=1..8, t=-6..6 and seven input/evaluation pairs, all 5,824 checks matched the direct frame contraction and the integer certificate; 5,733 have det Q>1. Actual Q values and source block evaluations remain uncomputed; there is no measured native speedup, Lean replay, improved bound, or independent proof.
