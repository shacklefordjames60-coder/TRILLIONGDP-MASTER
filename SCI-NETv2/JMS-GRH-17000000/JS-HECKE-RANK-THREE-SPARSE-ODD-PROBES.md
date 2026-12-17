# JShackleford CMIE: sparse odd probes for the rank-three bound

This shortens the [all-sector cutoff](JS-HECKE-RANK-THREE-ALL-SECTOR-CUTOFF.md). At its fixed admissible example, sectors with positive outside degree at every odd letter need at most twice P^30 odd probes per even target, instead of P^40. The improved normalized upper bound still exceeds the target.

## Only one possible two-column ambiguity

Keep n=P^5 and N=20. Fix an exact even complement vector and fix the odd complements modulo P³. At each odd letter write the complement as r+P³x with 0≤r<P³. If the outside degree is positive then every odd block degree is below P^5, so 0≤x<P². After subtracting the contribution of the fixed coordinates and dividing the odd part of the weight congruence by P^4, a unit modulo q−1, the ten quotients are the digits of one base-P² integer in [0,q−1]. Thus at fixed weight there is a unique column except for the pair of endpoints 0 and q−1. At those endpoints every quotient is respectively 0 and P²−1.

Use all odd complements d below P³, truncated at the actual block degrees. The tensor binomial matrix isolates the odd residue tuple. The endpoint columns remain a pair, but they are distinguished by a single extra digit at one fixed odd position i: also use probes with d_i=P³+j_i, other d_s=j_s, all j_s<P³. Lucas shows these multiply the residue-tuple evaluation by x_i modulo P, respectively 0 and P−1. If an endpoint pair exists, the degree in that position is at least (P²−1)P³, so the extra probes are valid there. If the block is too small for that extra band then no endpoint pair exists, and that band is unnecessary.

The binomial matrix in the even coordinates remains triangular, with a diagonal block of size one or two for each even vector at fixed weight and odd residue. The extra row gives rank two when required; grouping into these blocks preserves the upper-triangular minor. Therefore the sparse probe set gives the same full-rank assertion on all eligible even pivots. An exhaustive small-base replay checked 137,193 integer representatives and found exactly the predicted endpoint alias.

## Tightened scalar bounds

The new largest odd probe is D=2P³−1. With the same h, replace the old even and odd cutoffs by
```
K'_e = h + floor((n+P D)/(P²−1)) + 1,
K'_o = h + floor((P n+D)/(P²−1)) + 1.
```
Let S(k)=k(n+1)−k(k−1)/2, and let K_e,K_o be the old cutoffs. For the all-positive odd outside sectors, the upper dimension is at most [S(K'_e)(S(K'_o)−(n+1))]^10. For sectors with at least one zero odd outside degree, keep the old bound, but subtract the all-positive portion of the odd sum. Their upper dimension is
```
S(K_e)^10 * (S(K_o)^10 − (S(K_o)−(n+1))^10).
```
Adding the two and normalizing as before gives, by integer comparison at P=2^61−1, an improvement greater than 2^9 over the preceding bound. It still does not prove the estimate. In particular the improvement does not remove the remaining power-of-P gap. The next priority is a joint constraint beyond the separate even/odd cutoffs, rather than more digit-band optimization. No Lean run or independent RH proof.
