# JShackleford CMIE: the one-predecessor incidence budget is insufficient

This tests the sum of the [sector bounds with incidence powers](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/e1c04c9f0b788af2cbd456ac7af2a9799981b211/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-INCIDENCE-POWER-BUDGET.md). It rules out this particular way of finishing the count, not the actual Hecke estimate. All counts below give a lower bound on the proposed **upper bound**, not on the compatible space.

Fix even N, k and r with both blocks of rank at least two, and use common degree n per letter. Let U=floor(n/(2P²)). Consider all sectors whose distinguished block degree M_s is between 0 and U at every letter; its complement D_s=n−M_s is at least n−U. For each i, after omitting the predecessor j, one term of remaining weight is P^{N−2}=q/P². Thus
```
q M_i − sum_{s != j} w_{is} D_s
<= q U − (q/P²)(n−U) < 0.
```
Neither whole-sector vanishing nor the one-predecessor factor test triggers, even at H=0. Therefore the sector budget includes the full untrimmed sector-dimension sum on this family.

If the distinguished block has rank a, the sum for this letter is at least
```
binom(U+a,a) * binom(n−U+k−a−1,k−a−1).
```
This follows by bounding the complement's number of monomials below by its value at degree n−U and summing the distinguished block's monomial counts over degrees 0 through U. Over a pair of letters ranks a alternate between r and k−r. Dividing by the corresponding unrestricted degree-n monomial count squared gives a lower bound of order at least (U/n)^k, with a positive constant depending only on k,r when n≥8P². Consequently the ratio of this proposed bound times the two-block parahoric index to the unrestricted monomial count is bounded below by a positive constant times P^{N(r(k−r)−k)}. The index lower bound q^{r(k−r)} comes from the distinct graphs of all linear maps from an r-dimensional subspace to its complement.

For instance k=5, r=2 gives positive exponent N. More generally choose even N>12r fixed and n=ceil(C P^{3r}(log P)^5), with C sufficiently large for the upstream degree lower bound at fixed theta. Then n^4≤q for all sufficiently large P. Thus this excess is not outside the admissible range. As an independent integer check, at k=5, r=2, N=40, theta=1, P=2^127−1 and n=P^6 (N² k * 127)^5, the size conditions hold and the explicit normalized lower bound above exceeds 10^1526. No enumeration of the huge set of polynomials was needed.

## Faster route

Adding higher powers of the *same* factor cannot fix a family that triggers none. More generally, if a test only deletes at most h negative terms of the weighted sum and otherwise has this same trigger, even deleting the h biggest terms leaves a weight at least P^{N−1−h}. For 0≤h<N, the same argument with U=floor(n/(2P^{h+1})) gives residual normalized exponent N[r(k−r)−(h+1)k/2] when U grows at the chosen degrees. A positive exponent proves a barrier for that test design, not for a method using new joint constraints. This directs work toward multi-letter compatibility or a different argument rather than optimizing the one-predecessor sum. No independent RH proof or certification follows.
