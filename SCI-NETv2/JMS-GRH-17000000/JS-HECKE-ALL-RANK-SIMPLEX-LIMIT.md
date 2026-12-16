# JShackleford CMIE: adjacent-letter simplex limit in arbitrary fixed rank

The [rank-three triangular limit](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/683081f8faea134f55287584f57b9e49cec1d83f/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-RANK-THREE-TRIANGLE-LIMIT.md) extends to every fixed rank and even cycle length when the degree is large enough to resolve the deepest coordinate. This derives the leading factorial without the signed geometric volume identity.

## Setup and leading inequalities

Fix k≥2 and N even. Each letter has degree n, all root cutoffs are zero, and P tends to infinity with n/P^(k−1) tending to infinity. In each letter count row indices from its favored end (reverse rows at odd letters) and set u^i_j=P^(d_j) alpha^i_j/n, with d_j=min(2j,2k−2j−1) and d_0=0. The depth caps bound all u on exact arrays; u^i_0=1+O(1/P) on bounded boxes. Let m=floor((k−1)/2).

For the own row j at even letter i, divide its defect by n P^(−d_j). The leading part for j in 1,...,m is u^i_j+u^(i−1)_(k−j)−u^(i−2)_(j−1); for j>m it is u^i_j−u^(i−1)_(k−1−j). The reflected formula at odd letters is identical in the preferred indexing. Indeed the preceding letter enters with exponents 1+d_(k−j), 1+d_(k−1−j) and signs plus, minus respectively; two letters back enter with 2+d_(j−1), 2+d_j and signs minus, plus. For small j only the first of the preceding and the first of the two-back exponents match d_j; for large j only the second preceding exponent matches. All other contributions have strictly larger exponents, because earlier letters of the same parity have the same row depths but distances at least two greater. The denominators replace these powers by a common factor 1/(1−P^−N), contributing only smaller-order terms. The error is O(1/P) uniformly on bounded boxes for fixed k,N. Checked the leading exponent pattern on 4,950 exact row cases; the depth formula proves it for all k.

## Factor the coupled constraints

For each cyclic starting letter i, allocate the low coordinates a_j=u^(i+2j)_j for j=1,...,m, with a_0=1, and high coordinates b_j=u^(i+2j−1)_(k−j) for j=1,...,m. These variables satisfy
```
a_j + b_j <= a_(j−1),  with all coordinates >=0.
```
The corresponding high constraint b_j<=a_(j−1) is redundant. If k is even there is exactly one leftover middle-high coordinate c=u^(i+2m+1)_(m+1), constrained by 0<=c<=a_m; if k is odd there is none. Each coordinate occurs in exactly one such group, since each offset at its fixed row is a cyclic bijection. Thus the groups are independent even if the offsets wrap around N.

Replace a_j by the successive nonnegative differences w_j=a_(j−1)−a_j−b_j, retaining b_j (and c if present). The transformation has absolute determinant one. The final inequality is sum_j(w_j+b_j)<=1 for odd k, or sum_j(w_j+b_j)+c<=1 for even k. Each group is a standard (k−1)-dimensional simplex of volume 1/(k−1)!, and the limiting rescaled region has volume ((k−1)!)^(−N). This recovers precisely the factor the marginal row caps lose.

## Lattice asymptotic and its limitation

The product grid has cell volume (P^(k(k−1)/2)/n^(k−1))^N, since d_1,...,d_(k−1) permutes 1,...,k−1. Its largest mesh tends to zero by the degree assumption. The limiting product has boundary of volume zero. Compact inner subsets with every original limiting inequality strict lie in the exact scaled region for sufficiently large P, by uniform error and positivity of the favored rows. These subsets fill the simplex product up to a set of volume zero (strict nonredundant simplex coordinates also make the redundant high inequalities strict). Conversely the exact scaled regions lie in bounded outer neighborhoods of that product with volumes converging to its volume. Lattice Riemann sums give
```
eligible_count ~ (n^(k−1) / ((k−1)! P^(k(k−1)/2)))^N.
```
The full flag index is asymptotic to q^(k(k−1)/2), q=P^N, and the ambient composition count is asymptotic to (n^(k−1)/(k−1)!)^N. The flag-normalized ratio thus tends to one.

This is a discrete asymptotic for every fixed k,N, not the uniform estimate required by the Hecke argument. In particular the permitted degree can be too small for n/P^(k−1) to tend to infinity at unbalanced ranks; the deepest grid coordinates may then remain coarse. The next decisive test is to use the exact carry coupling to handle that coarse-grid regime rather than importing this asymptotic into it. No genuine combined Hecke bound or independent RH proof is claimed.
