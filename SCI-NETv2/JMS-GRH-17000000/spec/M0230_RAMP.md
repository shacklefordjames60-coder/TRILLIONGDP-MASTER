# M0.230 — Coupled ramp valuation and periodic tails
Creator / Originator: James Marcelle Shackelford | TrillionGDP (project attribution only).
NOT_CERTIFIED. Independent gates remain closed.

External context: Rubinstein, outline equation (12.14), page 36:
https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf
The ramp represents the difference between gross local gain and the cheaper
congruence cost. Actual rank corrections and simultaneous congruence choices
are external dependencies and are not proved by this module.

For p odd prime, gcd(p,q)=1, tau a unit modulo q, a>=0, kappa>=0,
V=sum_(j>=0) (a/p^(2j+1)-kappa(-p^(2j+1)tau))_+.
The first J terms V_J enclose the total:
V_J<=V<=V_J+a*p^(1-2J)/(p^2-1).
For integer weights choose J with a/p^(2J+1)<=1.
Only zero-weight partners can contribute beyond J.
Let L be the order of p^2 modulo q, and r_i=-p^(2J+1+2i)tau mod q.
The exact tail is a/p^(2J+1) times
(sum_(i=0)^(L-1) 1_(kappa(r_i)=0)*p^(-2i))/(1-p^(-2L)).
This follows by grouping the repeating zero-weight mask into cycles.
The code permits any supplied prefix before finding the exact tail.

Let U be all units, a_tau>=0, A=sum a_tau, K=sum kappa.
For every j the partner map permutes U, so summing positive parts gives
sum_tau (a_tau/p^(2j+1)-kappa(partner))_+ >=
(A/p^(2j+1)-K)_+.
For equal a_tau=a the aggregate is exactly sum_(u in U) F(kappa(u)),
where F(k)=sum_(j>=0)(a/p^(2j+1)-k)_+.
F is convex, hence equal weights minimize the aggregate at fixed total
weight for real weights. For integer weights a balanced allocation
minimizes it by discrete convex exchange; concentration at one coordinate
maximizes it by convexity. These conclusions apply only to equal orders
and all unit residues, not arbitrary restricted theta-lift index sets.

Reference limits: a and integer weights <=10^9, q<=512, p<=257,
prefix length<=128. Exact rational synthetic arithmetic only.
Observed baseline 407 tests, 405 passes, two expected failures.
Expanded 415 tests, 413 passes, two expected failures, zero unexpected.
No theta-lift valuation proof, local Lean replay, independent approval,
or certified artifacts.
