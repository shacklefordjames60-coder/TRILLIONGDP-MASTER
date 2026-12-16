# JShackleford CMIE: rank-three coupled cone has a triangular scaling limit

The [row-cap barrier](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/4966616f7a3d4cf1c71ecb56f75bc8cf6224a30d/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-DEPTH-CAP-COUNT-BARRIER.md) loses a factor 2 per letter at rank three. Keeping the nearest relevant letters recovers exactly that factor in the large-P limit, without using the general signed cone-volume formula.

Fix even N and k=3. Put all root cutoffs at zero and each letter degree at n. Let P tend to infinity along integers, with n/P² tending to infinity. At even letter i let s_i=P alpha_(2,i)/n and z_i=P² alpha_(1,i)/n. At odd letters reverse rows, setting s_i=P alpha_(0,i)/n and z_i=P² alpha_(1,i)/n. The remaining favored entry has normalized size 1−s_i/P−z_i/P². On admissible arrays the earlier [depth caps](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/e738f8f34010a0252e6418aa9a5247693c576818/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-BLOCK-DEPTH-MASS.md) bound these scaled variables uniformly at fixed N, because each is at most its parity total divided by n/P or n/P².

## Keep the coupled leading terms

For even i, the [defect formula](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/DefectCount.lean#L738-L748) yields
```
(P²/n) D_(0,i) = z_i + s_(i−1) − 1 + O(1/P),
(P/n)  D_(1,i) = s_i − 1 + O(1/P).
```
For the first line, the preceding odd letter supplies +s_(i−1) at normalized order P^−2, and the preceding even letter supplies −1 at that order. For the second line, the preceding odd letter supplies its favored row with a minus sign at order P^−1. Earlier letters add only O(P^−3) to the first unscaled normalized expression and O(P^−2) to the second; the weights are a geometric series. Cyclic distance is taken in 1,...,N (the same letter has distance N), so for N=2 the preceding even term in line one is the same letter and has exactly the required order. The reflected two equations hold at odd i with the same s,z notation. The errors are uniform on bounded coordinate boxes.

The limit constraints are therefore s_i,z_i>=0 and z_i+s_(i−1)<=1 for every i. The extra s_i<=1 constraints are redundant. Pairing each deep coordinate with the preceding shallow one partitions all 2N coordinates into N disjoint triangles of area 1/2. This identifies the missing factorial explicitly: independently bounding each coordinate by 1 gives a unit box, but the actual adjacent-letter coupling halves its area per pair.

## Exact lattice count asymptotic

The scaled mesh sizes are P/n for s and P²/n for z. They tend to zero by hypothesis, with mesh-cell volume (P³/n²)^N. For any fixed epsilon>0, the product of triangles of side 1−epsilon lies inside the rescaled admissible set for all sufficiently large P (favored entries remain nonnegative). Conversely the earlier uniform cap and the same defect expansions put the rescaled set inside the product with side 1+epsilon. These products have boundary of zero volume, so their mesh-cell counts converge to their volumes; then let epsilon tend to zero. Thus
```
eligible_count ~ (n²/(2P³))^N.
```
The rank-three full flag count is (q+1)(q²+q+1) ~ q³=P^(3N), and the ambient number of arrays is binomial(n+2,2)^N ~ (n²/2)^N. Hence the flag-normalized count tends to 1, not 2^N. This proves a restricted asymptotic for the integer cone; it is not a bound uniform in rank, in cycle length, or in a positive cut-off. It does not establish the combined operator bound or an independent RH proof. Next check whether higher-rank coupled leading constraints similarly recover simplex volumes and whether errors can be controlled without fixing N.
