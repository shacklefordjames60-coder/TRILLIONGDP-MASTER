# JShackleford CMIE: the depth-cap count reaches the residue exponent but loses a factorial

The [parity-aggregate depth caps](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/e738f8f34010a0252e6418aa9a5247693c576818/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-BLOCK-DEPTH-MASS.md) can be evaluated exactly at the scale relevant to flag normalization. They capture the right field-size exponent, but the relaxation alone cannot give the needed normalized constant.

Consider the full rank-k zero-defect cone, with all letter degrees n and even N. Put t=N/2. For even letters ignore the free row 0; at row j=1,...,k−1 let
```
d_j = min(2j, 2k−2j−1).
```
The list of d_j is a permutation of 1,...,k−1: the increasing branch contributes the even integers and the decreasing branch contributes the odd integers, with transition at the midpoint. For odd letters reverse rows. With X=Y=tn, the caps on the parity totals of these rows are between t n P^(−d_j) and (P/(P−1)) t n P^(−d_j), directly by factoring out the larger term in each displayed cap (including the endpoint). The free rows are then fixed by the letter sums.

The upper bound by rowwise stars and bars is, with c=P/(P−1),
```
count <= product_{d=1}^{k−1} [e(c n P^(−d)+1)]^N.
```
Here the row weight bound uses binomial(floor(t c n P^(−d))+t,t) <= [e(c n P^(−d)+1)]^t. If n>=P^(k−1) this captures P^(−N k(k−1)/2)=q^(−k(k−1)/2), the inverse flag exponent. But it does not capture the needed constant.

In fact this is not merely looseness of the stars-and-bars estimate. For each letter, independently choose each nonfree entry in [0,floor(n/P^d)] with its assigned depth d. These intervals respect every row's aggregate cap, and their sum is at most n/(P−1)≤n. The free entry can always fill the remaining degree. Thus the **cap-relaxed set itself**, even with each letter's exact degree, has at least n^(N(k−1)) q^(−k(k−1)/2) arrays (since floor(x)+1>=x). The full flag index is at least q^(k(k−1)/2): the standard product has factors 1+q+...+q^(j−1) for j=1,...,k. Dividing by the ambient binomial(n+k−1,k−1)^N yields a lower bound
```
[n^(k−1)/binomial(n+k−1,k−1)]^N,
```
which tends to ((k−1)!)^N for fixed k,N. Already for k=3 and N≥2 it exceeds 2 eventually, while the target is at most 1+theta≤2. This is a counterexample to sufficiency of the caps, not to the true defect or Hecke bound. The test of the depth permutation covered 32,640 entries through k=256; the parity argument proves it for all k.

**Faster-path decision:** keep the caps for pruning verified finite work, but do not refine marginal row bounds alone as a route to the sharp constant. The next analytical step must recover correlations between rows and letters (for example through the paired carry trace). The actual combined Hecke estimate and independent RH proof remain open.
