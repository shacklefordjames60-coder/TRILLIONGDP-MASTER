# M0.243 — Truncated Hausdorff feasibility and optimal atom mass
Project originator: James Marcelle Shackelford | TrillionGDP.
NOT_CERTIFIED; independent gates remain closed.

For moments m_0,...,m_N on [0,1], the truncated Hausdorff theorem
requires and suffices, for N=2r, that H_r=(m_(i+j)) and
K_(r-1)=(m_(i+j+1)-m_(i+j+2)) are PSD (omit K when r=0).
For N=2r+1 require X_r=(m_(i+j+1)) and Y_r=(m_(i+j)-m_(i+j+1)) PSD.
Necessity follows from integrating g(x)q(x)^2. Sufficiency follows
from the Markov-Lukacs representation of nonnegative univariate
polynomials on [0,1] and separation from the closed moment cone.
Reference: Monique Laurent, Sums of squares, moment matrices and
optimization over polynomials, Theorem 5.39.
https://homepages.cwi.nl/~monique/files/moment-ima-update.pdf

The exact PSD test returns a negative quadratic witness by symmetric
Schur elimination. A negative diagonal supplies a coordinate witness;
a zero diagonal with nonzero off-diagonal b supplies e_i+t e_j for
t=-b/(1+abs(a_jj)). Positive pivot elimination lifts a negative
Schur witness by adding the coordinate that cancels the cross term.
The resulting polynomial g(x)q(x)^2 is nonnegative on [0,1] and has
negative exact moment evaluation. This excludes any representing measure.

For a specified node x, removing atom mass w changes each block A to
A-w*g(x)*v*v^T, v=(1,x,...). If g(x)>0 and v is outside range(A),
no positive w is feasible. Otherwise the exact upper bound is
1/(g(x)*v^T A^+ v), by restricting to the range and applying rank-one
congruence. The minimum over active blocks and m_0 is attained, since
the residual moment sequence satisfies the truncated feasibility theorem.
Schur elimination calculates the range test and quadratic energy without
constructing a pseudoinverse. This is the sharp maximum mass at the
specified node, not an interval-mass optimizer or a unique measure claim.
Increasing prefix order cannot increase the maximum. For nested feasible
prefixes of an actual measure, compactness and moment determinacy imply
these maxima converge to the true atom mass (upper semicontinuity of
mass at a closed singleton).

Bounded reference implementation: exact rational moment orders 0 through
32, including zero mass and singular matrices. Synthetic data only.
Baseline: 511 tests, 509 ordinary passes, two expected failures.
Focused: 10 tests passed. Expanded: 521 tests, 519 ordinary passes,
two expected failures, zero unexpected failures. Legacy patch unchanged.
No actual Xi evaluation, Lean replay, independent approval or certification.
