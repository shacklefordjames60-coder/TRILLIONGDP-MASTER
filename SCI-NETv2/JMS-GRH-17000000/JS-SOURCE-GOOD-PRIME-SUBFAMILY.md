# JS-SOURCE-GOOD-PRIME-SUBFAMILY (2026-12-26 18:30 ET)

Status: source-dependent mathematical reduction, not a new Lean theorem/replay, no independent RH proof.

Pinned upstream: lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207.
Four actual files inspected:
- grh/src/New/Reduction/Zeros/Criterion.lean:37-88 (chooses d after rho, invokes h_bound only at chosen d, lines 75-77)
- grh/src/Lib/Analytic/QuadraticTwist.lean:732-835 (zero_density_quadTwist; existence via weighted prime series)
- grh/src/New/Reduction/Zeros/PrimeError.lean:414 onward (actual transform residues)
- grh/src/Lib/Analytic/Landau.lean:217 onward (one-sided removal of poles).

## Weaker sufficient lemma
Fix q0, a reduced residue class a congruent to 7 mod 8, 8 | q0, and 1/2 < beta < 1. Write epsilon=(beta-1/2)/18. Let S be any subset of primes in the class for which the eventual one-sided remainder estimate R_d(x)<=x^(beta-1) holds individually. The onset in x may depend on d. It suffices that either
(A) sum_{d in S} log(d)/d diverges, or
(B) limsup_{X->infinity} #S(X)/X^(1-epsilon)=infinity.

Proof: for any finite H>=0, the pinned zero-density theorem bounds the number of primes in the class with any twisted zero in Re(s)>=beta, |Im(s)|<=H by O_H,q0,beta(X^(1-epsilon)). If S consisted entirely of bad primes, condition B would contradict this bound. For A, use dyadic intervals [2^j,2^(j+1)): the bad-prime weights on a block are at most C*(j+1)*log(2)*2^(1-epsilon)*2^(-epsilon*j). Their series converges by a geometric derivative formula since epsilon>0. Thus A also contradicts containment in the bad set. Pick d in S outside the bad set with H=|Im rho| for each potential zero rho. The twist multiplicity n_d(s) vanishes throughout the selected finite box; the residue formula r_d(s)=(n(s)-n_d(s))/(phi(q0)*s*(1-s)) then has nonnegative real residue on all real x>beta (for x>=1 entireL nonvanishing, at 1 residue zero). The selected d has the required eventual bound by definition of S. Apply IsPolar.landau and obtain r_d(rho)=0. Since rho != 0,1 and n_d(rho)=0, n(rho)=0, proving no zero for any base character at rho. This is the same source argument with an explicitly weakened prime-family quantifier.

Even more directly for a particular rho it suffices to have one bounded prime d with n_d(x)<=n(x) on beta<x<1 AND n_d(rho)=0. No nonreal twist-zero exclusions elsewhere in the box are logically used by Landau; the box is a convenient sufficient choice via zero-density. These conditions cannot currently be assumed for d=9239.

The earlier checkpoint's universal quantifier is therefore sufficient as written upstream, not intrinsically required. For fixed beta, a lower count #S(X)>=c X^(1-eta) on an unbounded sequence with eta<epsilon suffices by B. Merely infinitely many primes or a fixed finite list does NOT suffice from this theorem; they might all be bad for some H. As beta decreases to 1/2, epsilon tends to zero. The result does not turn a single Hecke witness or an unverified prime set into a proof.

## Validation and next attack
Four pinned source inspections, symbolic dyadic summability and residue argument; no synthetic matrices or fresh formal replay. For sample beta=3/4, 3/5, 51/100, epsilon is respectively 1/72, 1/180, 1/1800; required counts become progressively closer to full exponent one. Reusable technique: restrict an analytic certificate to a sufficiently rich subfamily instead of uniform verification on every prime. No measured speedup: constructing such a family with genuine certified bounds remains open.

Independent benchmark remains 1048.26974 vs target 2. Next examine whether the actual exceptional-prime and degree/level constraints can be established for a family meeting A or B, rather than merely the fixed d=9239. The source-dependent improved normalization of the previous checkpoint is not an independent proof, and all upstream algebraic and analytic dependencies remain to be replayed or independently established.
