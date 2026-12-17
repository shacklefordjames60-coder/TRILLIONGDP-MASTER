# JShackleford CMIE: sum the forced-depth dimension bound exactly

This evaluates the [forced contraction depth bound](JS-HECKE-RANK-THREE-FORCED-CONTRACTION-DEPTH.md) for every sector at the fixed rank-three example. No individual sector or matrix is enumerated. The normalized upper bound is strictly between 1,024 and 1,025, versus the target of 2.

Use P=p=2^61−1, N=20, n=P^5, q=P^20 and h=486000. Write K for the forced-depth threshold. Keep the [previous all-sector odd-degree cutoff](JS-HECKE-RANK-THREE-ALL-SECTOR-CUTOFF.md): the outside degree t at each odd letter is below O=h+floor((Pn+P^4)/(P²−1))+1. For a pair put b=n−t. Independently summing over the even block degree a gives
```
B(b) = (b+1)(K+1)(K+2)/2
       + (K+1) sum_{k=1}^{floor(b/P)}(b−Pk+1).
```
The first term sums a≤K. In the second term a=K+k, and the odd degree after removing the forced contraction is b−Pk. Values K+floor(b/P) do not exceed n at the sample parameters. This calculation bounds the residual ambient space, not its compatible subspace.

For the second term define a prefix
```
F(x) = sum_{k=1}^{floor(x/P)} binomial(x−Pk+2,2),
```
which is polynomial in x and floor(x/P) after summing 1,k,k². This prefix counts the second sum in B(b) cumulatively: each k first contributes at b=Pk. The whole per-pair upper bound is
```
C = (K+1)(K+2)/2 · [O(n+1)−O(O−1)/2]
    + (K+1) [F(n)−F(n−O)].
```
The pairs are disjoint, so normalize C^10 by multiplying by q²+q+1 and dividing by binomial(n+2,2)^20. Exact integer arithmetic gives 1024 < normalized bound < 1025. The prefix identity was replayed on 1,212 small arithmetic cases.

Along the same fixed-N family n=P^5, K is asymptotic to n/P² and O to n/P. The second term in C is asymptotic to n^4/(2P^4); the normalization consequently tends to 2^10. Merely increasing the prime or removing rounding error in this upper count does not bring it to 2.

**Next mode of attack:** find an extra constraint on the residual quotient, for example by comparing the two possible neighboring pairings, rather than repeatedly refining this exact count. No Lean replay, all-scale Hecke estimate, or independent RH proof.
