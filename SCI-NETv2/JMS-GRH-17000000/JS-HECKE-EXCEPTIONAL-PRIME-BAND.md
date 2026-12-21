# JShackleford CMIE — exceptional-prime band before native field construction

The pinned [marked-prime source](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L224-L235) requires an exceptional prime p below x₁ with odd order d=o₀ of -p modulo q₀, and d≤r where r is the least nonnegative exponent with m≤p^r. These two requirements alone give a compact necessary screen on (p,d), independent of the choice of level primes or representatives.

Since d is odd, q₀ divides p^d+1 and hence q₀−1≤p^d. Since d≤r and d≥1, p^(d−1)<m (strict, including the equality boundary where r≤d−1). In particular q₀−1≤p^d<p m. Therefore p must exceed (q₀−1)/m, and the following band is necessary:

* d=1: p≥q₀−1 and p≡−1 mod q₀, with no upper bound from d≤r.
* d>1: (q₀−1)^(1/d) ≤ p < m^(1/(d−1)), also p<x₁.

To reject a proposed odd d>1 without roots or logarithms, compare (q₀−1)^(d−1) against m^d. If the former is at least the latter, the band is empty, even before requiring p to be prime. In the same way, q₀−1≥m x₁ rejects every d since p<x₁. Use these only as arithmetic preconditions for the cited exceptional-prime predicate; a nonempty band does not establish inertness, exact order, or the exclusions p≢±1 modulo m. It does not produce the auxiliary level primes or any field, class or pairing data. No actual admissible tuple was found, and neither the numerical benchmark nor proof status changed.
