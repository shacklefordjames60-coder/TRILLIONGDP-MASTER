# JShackleford CMIE: why the rank-two count cannot extend by support alone

**Proved obstruction:** In every rank k≥3, counting the monomials that survive the boundary-defect tests for the identity translate alone cannot prove the normalized Hecke bound. This concerns an upper-bound method, not a counterexample to the actual Hecke bound.

Let k≥3, 1≤r<k, P≥2, q=P^N and n≥max(8,k−1). Use the boundary root (a,a')=(r−1,r). In letter s write y_s for the exponent of the selected root variable (row a' at even s, row a at odd s), and z_s for the other root variable. The [pinned source weights](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/TwistingData.lean#L157-L187) give the boundary defect at i as

    y_i + (sum_s P^((s−i) mod N) (y_s−z_s))/(q−1).

Take independently in each letter 0≤y_s≤floor(n/(8P)) and ceil(n/4)≤z_s≤floor(n/2); distribute the remaining degree arbitrarily among the k−2 other rows. Then y_s−z_s≤−n/8, and the sum of the cyclic powers is (q−1)/(P−1). Thus the defect is at most n/(8P)−n/(8(P−1))<0. The family survives any nonnegative cutoff for the identity translate.

There are at least n/(8P) choices of y and n/8 of z in each letter. The remaining degree R is at least n/4, so the number of weak compositions among the other rows is at least (n/4)^(k−3)/(k−3)! (including k=3). The total number V of degree-n monomials in one letter is binomial(n+k−1,k−1)≤(2n)^(k−1)/(k−1)!. Hence a fraction at least c_k/P survives in each letter, where

    c_k = (k−1)(k−2) / (64 · 4^(k−3) · 2^(k−1)).

The parahoric index is the number of (k−r)-planes over the residue field with q elements: the reduction map is surjective, and the block-lower-triangular subgroup stabilizes the last k−r coordinates. At least q^(r(k−r)) planes occur as graphs of linear maps into the complementary r coordinates. Multiplying the identity-support count by this index and dividing by V^N therefore gives at least

    [c_k P^(r(k−r)−1)]^N.

This diverges as P grows in every k≥3, even though n is not restricted to the coarse-grid regime. For k=3,r=1,N=20,theta=1 and the prime P=2^61−1, take n=P^5. Then n^4=q and P²>(60 ln q)^5 (use ln q<1,220 and 73,200<2^17), so the two published degree-size conditions hold. The lower bound is (P/128)^20>2, already exceeding 1+theta at the first higher rank.

An exact-integer replay over 75 small parameter families checked 9,600 sample boundary-defect evaluations in this family. This is distinct from the earlier full-flag/coarse-grid obstruction: it isolates the cost of simply discarding the nonidentity Levi conditions, even at fine degree. Rank two avoids that loss because its Levi acts diagonally. The next shortest higher-rank test is k=3,r=1: use unipotent translates from the 2×2 block to derive additional independent coefficient constraints before spending effort on counting. No Lean build, higher-rank positive estimate, or independent RH proof is claimed.
