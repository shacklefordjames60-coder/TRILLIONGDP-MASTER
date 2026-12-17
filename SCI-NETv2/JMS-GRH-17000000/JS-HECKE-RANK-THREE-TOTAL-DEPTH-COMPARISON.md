# JShackleford CMIE: exact test of the total-depth shortcut

In the uniform sector of [the second incidence checkpoint](JS-HECKE-RANK-THREE-SECOND-INCIDENCE-POWERS.md), the [one-variable majorant](JS-HECKE-RANK-THREE-TOTAL-DEPTH-MAJORANT.md) **does not improve the exact ambient bound**. It is slightly larger. This is a limitation of the aggregation, not a counterexample to the desired Hecke bound.

Take P=2^61−1, n=P^5, A=floor(n/P²)+floor(n/(2P³)), b=n−1 and D=PA+b. Each depth lies in [0,T] for T=min(A,floor(b/P)). The exact aggregate before imposing second incidence is ((T+1)(D+1−PT))^10. To evaluate the proposed majorant, put M=10(B−hV), K=wC and
```
H(E)=w(10(D+1)−2PE)−(P²+1)max(0,M+KE).
```
It was positive on the endpoints of both affine pieces. Sum H(E)^10 times the number of bounded depth tuples at total E, dividing by (10w)^10. Group inclusion–exclusion by the size s of the chosen subset (all caps equal), start its summand at E=s(T+1), and split at E=ceil(M/(−K)). This leaves 11 nonempty polynomial intervals. Summing each by forward differences through order 19 and exact binomial weights gave a relative excess over the ambient aggregate strictly between 10^−38 and 10^−18.

The positive total margin occurs only for E<L=ceil(M/(−K)); L≤T+1, so that part contains exactly binomial(L+9,10) tuples. The fraction of all bounded depth tuples in that region is less than 10^−183. The much sharper earlier first-layer result therefore does not turn into a gain under this averaging method. With the established normalization (q²+q+1)/binomial(n+2,2)^20 even this sector's majorant is below 10^−1463. Beating 2 in this single tiny sector is not evidence that the full sector sum beats 2.

**Next mode of attack:** keep the positive margins on individual edges instead of clipping only their sum, and prioritize sectors that contribute appreciably to the aggregate. The combined bound and independent RH proof remain open.
