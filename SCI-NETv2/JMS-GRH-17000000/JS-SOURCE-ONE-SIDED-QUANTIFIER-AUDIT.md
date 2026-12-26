# Audit the one-sided reduction and the actual missing quantifier — 2026-12-26 18:00 ET

Status: conditional analytical consequence of the earlier source refinements, not a new Lean replay, independent RH proof or evaluation of the genuine weighted Hecke pairing. Pinned upstream lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207. Extends 03123588ead89608367625be9287cff41d8e32fa.

The immediately preceding conditional expression is
  m*rem/(faB^2) <= [(5.140593+1/40)/B+(1/120)/B^(5/6)+(13/256)/B^(11/6)+(16+39/256)/B^2]/(1-4/B^2).
Do not use its numerical value at B=10^12 as a proof threshold. Multiplying by B^(5/6), every surviving positive correction decreases as B grows, and the denominator increases. The exact rational left endpoint is below 3/50. Equivalently
  m*rem <= (3/50) fa B^(7/6), B>=10^12,
conditioned on the entire chain of proposed source refinements.

OneSidedBound.lean L33–67 gives the actual transfer from remainder to R_q0(x), using f=phi(q0)*T, T=#aPlaces, U=#bPlaces, T/U<=B:
  R_q0(x) = rem/(a U)+R_q0(x1)-(T/U) R_1(x1).
Replacing only the source star inequality bound by the above proposed bound gives
  R_q0(x) <= (3/50) phi(q0) B^(13/6)/m + |R_q0(x1)| + B|R_1(x1)|.
Keep actual U positive and the original source scale hypotheses. L74–89 admits data B<=2*x^delta, m>=sqrt(x), log x1>=x^(delta/12) for each 0<delta<1/100 and all sufficiently large integer x. L95–117 provides |R_q0(x1)|,|R_1(x1)|<=x^-2 by the upstream PNT theorem. Since 2^(13/6)<5 (compare sixth powers) the resulting conditional eventual integer bound is
  R_q0(x) <= [(3/10) phi(q0)+3] x^(-1/2+13delta/6).
The original source L125–155 used (64 phi(q0)+3) x^(-1/2+6delta). For q0=18480, phi=3840, the replacement constant is 1155 versus 245763, at the respective exponents. The source floor+real extension L157–181, L218–235 absorbs the constant using a further x^delta; choose delta=min(1/200,epsilon/4). Then (19/6)delta<=epsilon and the same eventual R_q0(y)<=y^(-1/2+epsilon) follows IF all revised algebraic dependencies are established. The refined eventual exponent is not a claim of better numerical performance for a finite range.

Crucial quantifier audit: OneSidedBound L239–267 proves half-plane nonvanishing by taking q0=18480*q for a character of modulus q. Its criterion needs the eventual one-sided bound for **every prime d congruent to q0/2-1 modulo q0**, not merely the named example d=9239, nor a single marked-prime operator. For the classical zeta case q=1 the modulus q0=18480 is appropriate; a single d example is still insufficient. Full Dirichlet GRH additionally requires the argument at every inflated modulus, not just phi=3840. Some previous estimates would generalize by phi(q0)>=3840 but that has not been replayed. New.Main L28–65 passes from nonvanishing to the critical line by the functional equation, not by a further finite zero sweep.

Validation: two exact rational scalar comparisons (the 3/50 endpoint, 2^13<5^6) and 1000 rational examples checking the epsilon slack, total 1002. Those elementary steps are not a verification of existence of admissible data, the one-sided criterion, underlying source algebra, or the genuine matrix. The independent reconstructed benchmark remains 1048.26974 vs 2. The conditional estimate, although much smaller, does not resolve that separate certificate. Next prioritize a documented dependency DAG and genuinely evaluable certificate in the independent line, rather than more unsupported finite bound reductions. Reusable result: a precise interface from a lattice-height remainder to a smoothed prime-sum error exponent.