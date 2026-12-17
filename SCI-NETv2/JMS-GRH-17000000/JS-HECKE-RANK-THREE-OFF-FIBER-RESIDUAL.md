# JShackleford CMIE: subtract the frozen-pair rows exactly

This explains why the [new pair certificate](JS-HECKE-RANK-THREE-COMBINE-PAIR-FIBERS.md) cannot simply be added to the earlier pivot count. Its diagonal fiber entries can be canceled by eligible rows with smaller even targets. The resulting off-fiber rows have a short formula, including a nonzero second-digit example.

Use the same rank-three admissible example and same prime P=p. Fix a sector with neighboring odd j and even s=j+1, m_s≥3P³, a weight block, and an outside complement vector u. On its diagonal fiber let T=floor((δ_j+Pδ_s)/P); this is fixed by the weight. As before use sign-rescaled columns. For a new probe take d_s=0,d_j=P l, 0≤l<P³, and d_out=u, so the diagonal fiber row is binomial(T−x,l) with x=δ_s. For its compensating rows take d_s=d,d_j=0,d_out=u for 0≤d≤l, so their entries there are binomial(x,d).

All compensating targets are forbidden: m_s−d≥K=K'_e, the immediately preceding opposite exponent is zero, and the sum of all other negative contributions is at most n(S−w)/(q−1), where w=P^19, S=(q−1)/(P−1). The exact comparison K−h>n(S−w)/(q−1) holds. These are eligible rows in the earlier *even-target range*, but this does not assert that every such row was included in the earlier triangular minor.

Subtract from the new row the combination of the compensating rows with coefficients
```
(-1)^d binomial(T−d,l−d).
```
Indeed, the identity
```
binomial(T−x,l) = sum_{d=0}^l (-1)^d binomial(T−d,l−d) binomial(x,d)
```
follows by expanding (1+t)^(T−x) as (1+t)^T times (1−t/(1+t))^x. Terms with d>x are zero; in the range used, T≥l whenever required for a nonzero column, or generalized binomials can be used for negative top arguments. The identity was replayed exactly on 15,376 triples.

## What survives outside the diagonal fiber

On a later fiber v≥u, write T'=floor((δ'_j+Pδ'_s)/P), x'=δ'_s, and let F be the common product of outside binomials binomial(v_i,u_i). Lucas and the same reflection identity give the residual entry
```
F [binomial(T'−x',l) − binomial(T−x',l)]     modulo P.
```
For the second binomial the generalized integer convention applies if T−x'<0. On the diagonal fiber T'=T, so the residual is exactly zero. Outside vectors v not componentwise above u are also zero. Any rank gain from these subtracted rows must therefore come from strictly later fibers, not from the old diagonal certificates counted twice.

For example take j=1,s=2 and change an outside coordinate δ_3 by +1 while changing δ_s by −P and leaving δ_j fixed. This preserves exact weight and gives T'=T−P. At l=P the bracket is −1 modulo P: the two top arguments differ by P and the P-digit controls binomial(x,P) modulo P. The outside multiplier is u_3+1, nonzero if u_3 is not −1 modulo P. Such moves fit in the interior of the previous support family by keeping both columns away from interval endpoints. This illustrates genuine mixing between fibers; it does not count independent residual rows.

**Next fastest route:** build a triangular minor on later fibers using these explicit carry moves, rather than summing two separate on-fiber ranks. No uniform bound, Lean certification, or independent RH proof.
