# JShackleford CMIE: retain local degree caps in the cyclic transfer bound

The [preceding grouped transfer](JS-HECKE-RANK-THREE-CYCLIC-TRANSFER-BOUND.md) forgot both the forced cap a≤K and the displayed t-dependent part of the adjacent inequality. These can be restored in part without adding transfer-state dimensions.

As before x=t+Pa in the source slot and y is its successor. Write pK here for the product P·K and define t_min(x)=max(0,x−pK). From a≤K one gets t≥t_min(x). Thus the neighboring inequality and the nonnegative residual odd degree require
```
y + (x+t_min(x))/P² + 2e/P ≤ L0,
e ≤ floor((n−t_min(x))/P).
```
The binary quotient dimension is D+1=n+x−2t−Pe+1, at most n+g(x)−Pe+1 where g(x)=x−2t_min(x). The multiplicity at x is at most min(K,floor(x/P))+1, obtained by counting possible nonnegative a; any other constraints only decrease it.

On a source bin I=[l,r], both x+t_min(x) and t_min(x) attain their minima at l. The function g peaks at pK, so take its maximum on the bin by clipping pK to [l,r]. Bound y by its target bin's lower endpoint. These choices jointly give a safe cap E and a safe g for the bin, because they relax each constraint separately. Sum n+g−Pe+1 up to E and multiply by the exact sum of the capped multiplicities over the target bin. The associated capped prefix count is H_K(L)=(m+1)(L+1)−P m(m+1)/2 with m=min(K,floor(L/P)), or zero at negative L. The weight of the dimension factor belongs to the source bin, where e lives; using target multiplicity is valid because every target is also a source exactly once in the cyclic trace.

At P=5,N=400,n=5^100, repeat the 64-bin transfer with upward rounding in units of C/10^9 for the same reference C as before. Exact powering and integer comparison give
```
1936·10^−18 ≤ rounded capped cyclic bound / C^200 < 1937·10^−18.
```
This is more than 490 billion times smaller than the uncapped cyclic estimate. The normalized result still exceeds 2 (it lies between 10^37 and 10^38). This is progress on the upper certificate only, not a lower bound on the space, a Lean check, or an independent proof.

**Next mode of attack:** average over t exactly at fixed x, rather than maximizing its two effects independently, and use the residual degree limits from both incident factors.
