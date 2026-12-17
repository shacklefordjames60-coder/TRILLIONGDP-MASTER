# JShackleford CMIE: adjacent depth coupling cuts the fixed-prime loss

The [separable fixed-prime certificate](JS-HECKE-RANK-THREE-FIXED-PRIME-LOSS.md) forgets which depths neighbor each edge. Keeping just one neighboring depth yields a much smaller explicit bound, though it still misses the target at small P.

Use j→k=j+2 for neighboring odd slots and i=k+1 for the even target. Index the residual even degree following odd j by a_j here, with t_j the odd outside degree and e_j its contraction depth. Put x_j=t_j+Pa_j, so the residual odd degree is b_j=n−t_j−Pe_j and the original even inside degree is a_j+e_j. At the joint zero corner, keep the positive odd corner terms for j and k, and keep the correction a_j+e_j in the even slot following j. The latter slot has weight w/P. All other terms can be bounded below by minus n times their weight. Thus
```
B_i/w ≥ x_k + x_j/P² + (a_j+e_j)/P
        − n[(S−w)/w − 1/P²].
```
A surviving piece satisfies B_i/w−hV/w≤d_j≤(Pa_j+b_j)/P². Substitute for b_j and cancel a_j/P on both sides. This improves the necessary condition to
```
x_k + (2t_j+Pa_j+2Pe_j)/P² ≤ L0,
L0 = [n(S−w)+hV]/w.
```
In particular x_k+2e_j/P≤L0. This still couples neighboring depths, but it pairs each (t_k,a_k) with precisely one other depth. Meanwhile the dimension product is at most the product of (PK+n−Pe_j+1); reindex the factors cyclically and sum independently over the new triples. The per-pair bound is
```
C = sum_{e=0}^T H(floor(L0−2e/P)) (PK+n−Pe+1),
H(L) = #{(t,a)≥0 : t+Pa≤L}.
```
A negative cutoff contributes zero. On each residue class of e modulo P², both L and floor(L/P) vary affinely, so the sum is cubic there and can be evaluated by finite differences, splitting if the cutoff changes sign.

For the same admissible P=5, N=400, n=5^100 test, all cutoffs are positive. Exact summation over 25 residue classes and integer cross-multiplication gives
```
10^51 < (q²+q+1) C^(N/2) / binomial(n+2,2)^N < 10^52,
```
versus between 10^105 and 10^106 for the uncoupled certificate. In the fixed-P limit the normalized per-pair growth factor is 2∫_0^1 (P/(P−1)−2u/P)^2(P/(P−1)−u) du, by the same scaling and a Riemann sum. At P=5 this is exactly 1451/800, compared with 27/8 before, so this simplification still grows exponentially.

**Next mode of attack:** retain the discarded neighboring t_j and a_j terms or impose the outgoing and incoming capacity inequality simultaneously. These numbers are upper bounds on the same residue-space model, not lower bounds on actual defects. No independent RH proof or Lean replay.
