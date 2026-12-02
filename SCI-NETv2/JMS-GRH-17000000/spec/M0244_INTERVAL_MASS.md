# M0.244 — Closed interval moment-mass certificates
Project originator: James Marcelle Shackelford | TrillionGDP.
NOT_CERTIFIED. Independent gates remain closed.

For feasible moments m through degree N and closed I=[a,b] in [0,1],
maximize y_0 subject to y in the truncated moment cone on I and m-y in
that on [0,1]. Restriction of any representing measure gives a feasible
split, and any split gives a measure with interval mass at least y_0.
Affine change of coordinates converts the first cone to M0.243; singleton
support requires y_j=y_0*a^j and y_0>=0. The feasible split set is compact.
The polynomial dual minimizes sum p_j*m_j for degree <=N with p>=0 on
[0,1] and p>=1 on I. No duality gap: the cone of (moment vector,t) for
positive measures on [0,1] with t<=mass(I) is closed by weak compactness
and upper semicontinuity of closed-set mass. Strictly separate (m,U+eps)
from this cone; the separating functional has strictly negative t
coefficient in the nonnegative-on-cone convention, since (m,U) is in
the cone. Normalize to -1 and test on Dirac masses to obtain a dual
majorant with objective <U+eps. Dual attainment is not asserted.
Reference: Bertsimas and Popescu, SIAM J Optim (2005), DOI
10.1137/S1052623401399903.

Implementation verifies supplied rational primal splits and dual majorants
using nonnegative Bernstein coefficients on [0,1] and on I for p-1.
This is sufficient, not necessary for polynomial nonnegativity; rejection
means this certificate did not establish the majorant, not that it is false.
No general optimization solver is supplied. Equal primal and dual bounds
prove optimality; positive gap is unresolved. Order budget 0 through 32.
Uniform moments (1,1/2,1/3), I=[1/3,2/3]: p=(9/2)x(1-x), and atoms
of mass 3/8 at each interval endpoint and 1/8 at each of 0,1 prove U=3/4.
Synthetic reference data only, no actual Xi or infinite positivity claim.
Observed baseline 521 tests, two expected failures; focused 10/10 passed;
expanded 531 tests, 529 ordinary passes, two expected failures and no
unexpected failures. Legacy archive unchanged. No Lean replay or approval.
