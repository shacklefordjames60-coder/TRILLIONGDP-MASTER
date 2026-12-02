# M0.248 — Positive Jacobi trace tails and determinant convergence
Project originator: James Marcelle Shackelford | TrillionGDP.
NOT_CERTIFIED. Independent gates remain closed.

For a bounded positive Jacobi operator J, trace class is equivalent to
sum b_j<infinity, with trace equal to that sum. Positivity gives
|a_(j+1)|^2<=b_j*b_(j+1). Compactness is equivalent to b_j->0 for
positive bounded Jacobi operators: necessity follows from weakly null
basis vectors, sufficiency from vanishing diagonal and shift tails.
For N>=1 the trace norm of J-P_N J P_N is bounded by 2|a_N| plus the
omitted positive block trace tau_N=sum_(j>=N)b_j.

By min-max, ordered eigenvalues of the positive compression, padded
with zeros, are termwise <= those of J. Their total deficit is tau_N.
Telescoping products with each remaining factor bounded by 1+R*lambda
and hence by exp(R*lambda) proves the disk determinant error bound
R*tau_N*exp(R*trace J). For real t>=0 and t*||J||<=1 all factors are
in [0,1], giving 0<=D_N(t)-D(t)<=t*tau_N. This is a spectral-product
bound, not a bound on arbitrary trace-class operators.

Analytic reference model: b_j=c*s^(2j), a_j=rho*c*s^(2j-1) (j>=1),
c>0, 0<s<1, 0<=rho<=1/2. It is D^(1/2) K D^(1/2), where D is the
positive diagonal b_j and K has unit diagonal and off-diagonal rho.
The quadratic form bounds (1-2rho)I<=K<=(1+2rho)I prove positivity
and ||J||<=c*(1+2rho). Trace=c/(1-s^2), tau_N=trace*s^(2N).
Finite determinants computed by the tridiagonal continuant recurrence.
For u=R*trace<=32 use exp(u)<=(1-u/64)^(-64) for a rational disk bound.
Real enclosures require t*c*(1+2rho)<=1 and t>=0.
Reference budgets: exact rational input coordinates <=10^6 in numerator
and denominator, orders 1..64. No actual Xi computation or operator
correspondence is claimed. Finite determinant checks at real arguments
are regression fixtures, not independent proof of complex disk bounds.

Baseline 561 tests (two expected failures). Initial 569 tests included
one erroneous expected determinant in a new fixture: 447/1024 instead
of 111/256. Corrected only that test value, retained failure logs.
Final focused 8/8; full 569 tests, 567 ordinary passes and two expected
failures, zero unexpected failures. Legacy archive unchanged.
