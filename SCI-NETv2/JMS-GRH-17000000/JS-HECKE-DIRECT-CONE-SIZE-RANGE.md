# JShackleford CMIE: size limits of the direct Hecke cone shortcut

## Question

Does the [direct unit-cell cone bridge](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/4bfc84e3cec04ce74ddb8ebaf9064ccb09126397/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-DIRECT-ARITHMETIC-CONE-BRIDGE.md) fit the [published large-degree hypotheses](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean#L375-L390)? In some ranks, yes; in general, no. This is a comparison of sufficient bounds, not a counterexample to the Hecke estimate.

## Quantified positive range

Let (P\ge5), (N\ge2) be even, (q=P^N), (k\ge2), (1\le r\le k/2), (0<\theta\le1), and write (L=Nk\log(q)/\theta). Assume (n\ge L^5P^{3r}) and (0\le h\le50Nk^2\log(q)). If (2(k-1)\le3r), the direct bridge gives the normalized bound (1+\theta), conditional on the same geometric cone-volume identity as that bridge.

Indeed the endpoint increments satisfy
```
sum_s E_s <= Nk + (N/2) h P^(2r) + Nk (25/24) P^(2(k-1)).
```
The last term uses the geometric series at ratio (P^{-2}\le1/25). Divide by (n), use the two exponent inequalities (2r\le3r) and (2(k-1)\le3r), and multiply by (k-1). The result is at most
```
(k-1) Nk (49/24 + 25 theta L) / L^5
<= theta (49/24 + 25 L) / L^3
<= theta/2 <= theta/(1+theta).
```
Here (Nk\le\theta L), (k-1\le L), and (L>8). The penultimate inequality follows by bounding the two decreasing powers of (L) at (L=8). In particular this covers (k=2,r=1) and (k=4,r=2), but not (k=3,r=1). This does not assert that every arithmetic input to the cone comparison has now been proved independently.

## Explicit asymptotic obstruction even to the exact slab-product comparison

Take (k=3,r=1,N=16,\theta=1), hold (h) fixed, and let the prime (P) tend to infinity. Set (n=\lceil(48\log(P^{16}))^5P^3\rceil). Then (n^4\le P^{16}) eventually, because (n/P^4\to0). This family satisfies the published size conditions. Yet on every even letter the increment includes (6(P^4-1)), so (E_{\rm even}/n\to\infty). Even without relaxing the slab-volume formula, the ratio of the degree slab to the corresponding number of monomials is
```
((n+E)^3-(n+E-1)^3) / (3 (n+1)(n+2)).
```
It diverges on even letters and tends to 1 on odd letters. Thus using exact slab factors, rather than their exponential upper bound, does not repair the shortcut in general.

**Next proof target:** retain the coefficient-injection reduction, but replace the unit-cell shift for the within-block roots with a construction whose degree cost is (O(\mathrm{poly}(N,k,h)P^{2r})), or count directly without increasing degrees. More prime scans or sharper logarithmic constants cannot fix the exhibited exponent mismatch. The exact geometric fraction, the actual combined arithmetic Hecke bound, and an independent RH proof are not established here.
