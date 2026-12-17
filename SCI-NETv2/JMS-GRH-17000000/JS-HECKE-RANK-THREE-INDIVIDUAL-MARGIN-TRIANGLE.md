# JShackleford CMIE: individual edge margins beat the target in the fixed rank-three model

The [averaged margin](JS-HECKE-RANK-THREE-TOTAL-DEPTH-COMPARISON.md) loses its benefit on summation. Instead, use each edge to force the *entire* corresponding graded piece to vanish if that edge's required factor cannot fit. In the fixed model parameters below, summing the resulting restriction over all degrees and depths gives a normalized upper bound strictly below 2.

Use P=p=2^61−1, N=20, n=P^5, q=P^20, V=q−1, w=P^19, S=V/(P−1), h=486000. Keep the [first contraction threshold](JS-HECKE-RANK-THREE-FORCED-CONTRACTION-DEPTH.md) K=floor(h+n(S−w)/V). Every surviving graded piece has residual even degrees a_s≤K. As before, D_l=P a_{l+1}+b_l, where b_l is the residual odd internal degree. Hence D_l≤PK+n. The degree guard for all second incidences holds because (1+P²)(P+1)n<q+1.

For successive odd slots j,k=j+2 at even target i=k+1, the [variable corner margin](JS-HECKE-RANK-THREE-SECOND-INCIDENCE-SECTOR-SUM.md) has B_i≥w(t_k+P a_{k+1})−n(S−w). Indeed, the k term at its zero corner is exactly w(t_k+P a_{k+1}); each of the other odd and even terms is bounded below by −n times its own weight, and all those weights sum to S−w. The required edge power obeys d_j≥(B_i−hV)/w, even if the latter is negative. In any nonzero piece P²d_j≤D_j, by the edge factor's degree in slot j. Thus for *each* odd k, not just on average,
```
t_k+P a_{k+1} ≤ L,
L=floor([n(S−w)+hV]/w +(PK+n)/P²).
```
This proves a triangular necessary condition for every surviving degree/depth tuple.

For one pair, relax the constraints to t≥0, a≥0, t+Pa≤L, and depth 0≤e≤T=n/P. These variables encode the original sector and layer uniquely: the original odd inside degree was n−t and the original even degree was a+e. With m=floor(L/P), the number of nonnegative (t,a) choices is
```
H=(m+1)(L+1)−P m(m+1)/2.
```
For each valid tuple, its binary quotient dimension is at most D+1=P a+n−t−Pe+1≤PK+n−Pe+1. This final expression is nonnegative for every e≤T. Summing the enlarged depth interval gives U=(T+1)(PK+n+1)−PT(T+1)/2. By ignoring additional coupling and multiplying the ten one-pair sums, the sector-and-depth dimension sum is at most (HU)^10.

The normalization from the [prior all-sector calculation](JS-HECKE-RANK-THREE-FORCED-DEPTH-SUM.md) gives the exact rational comparison
```
1 < (HU)^10 (q²+q+1) / binomial(n+2,2)^20 < 1 + 10^−14 < 2.
```
This was checked by integer cross-multiplication at the stated parameters. It concerns all sectors and contraction layers **of this fixed rank-three model instance**, subject to the existing model reduction. It is not a result for every prime, rank, degree, actual Hecke lattice, or an independent proof of RH.

**Next mode of attack:** audit the reduction of the actual Hecke operator to this compatible-subspace count and see which of the hypotheses make the triangular restriction uniform.
