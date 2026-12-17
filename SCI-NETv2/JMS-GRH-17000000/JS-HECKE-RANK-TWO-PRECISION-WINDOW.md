# JShackleford CMIE: rank-two degree compatibility at actual Hecke precision

This checks whether the rank-two counting shortcut can coexist with the degree restriction on [the pinned averaging construction](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/AveragingMap.lean), using the precision in [ElementaryDivisorTheorem](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean). The illustrative earlier t=6 is not the precision of that construction.

Set k=2, P=p^f and N=2ell. The upstream formulas give c_0=k² fN, c=5N c_0, and t=3kc=120 fN². The residue cutoff used in the averaging result is h=3t=360 fN². The established rank-two count bound at this cutoff is (1+B/(n+1))^N, with B=h(P−1)+P. For fixed theta>0 a sufficient lower degree is
```
L=max(1, ceil((2+theta) N B/(2 theta))−1).
```
The exact upper integer degree from the averaging hypothesis is U=floor((P^ell−3)/(2N(ell+2)+1)). Thus L≤U is a precise sufficient compatibility test. It does not imply the other upstream hypotheses.

## Exact four-letter example and the separate size condition

For f=1, N=4 and theta=1/10 the matching lower degree is 241962 P−241921, not the earlier illustrative 798P−757. Requiring L≤U is equivalent to
```
P²−7984746 P+7983390 ≥ 0.
```
The quadratic is negative at both P=5 and P=7984745, hence throughout that interval by convexity. It is positive at 7984746 and increasing thereafter. The first admissible integer for these two inequalities is therefore 7,984,746; any use in the construction must separately restrict P to the appropriate prime powers. Exact degrees at P=7984745 missed by 42; at P=7984746 they overlap by 241,920.

If we also retain n^4≤P^N as a separate requirement, then N=4 forces n≤P, and the displayed sufficient lower degree exceeds P. So this four-letter overlap does not preserve that extra condition. For fixed even N≥6 and fixed theta>0, f≤log_2 P gives L=O_(N,theta)(P log P). The two upper degrees are asymptotically a constant times P^(N/2) and P^(N/4), respectively, both faster than P log P. Hence at fixed N≥6 the three constraints are eventually compatible even allowing f to vary. As an exact example with N=6, f=1, theta=1/10, P=2^61−1, the lower formula gives n=1882819968272377299014912, which meets the averaging size and n^4≤q.

The example deliberately does not impose the upstream original large-degree lower bound: the research question is which uses of that larger lower bound can be replaced in rank two. This verifies the counting and averaging parameter compatibility, not the other weighted pairing or global arithmetic steps. No uniform higher-rank bound or independent Riemann proof follows.
