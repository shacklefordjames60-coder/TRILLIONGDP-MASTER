# M0.247 — Rational Jacobi compression and Gaussian resolvent bounds
Project originator: James Marcelle Shackelford | TrillionGDP.
NOT_CERTIFIED. Independent gates remain closed.

For a feasible Hausdorff prefix through degree 2n-1, with positive
norms of monic orthogonal polynomials pi_0,...,pi_(n-1), construct
pi_(i+1)=(x-b_i)pi_i-beta_i pi_(i-1), b_i=L(x*pi_i^2)/h_i,
beta_i=h_i/h_(i-1), h_i=L(pi_i^2). The monic multiplication matrix K
has diagonal b_i, subdiagonal 1 and superdiagonal beta_i. It is similar
to the symmetric Jacobi matrix, has spectrum in [0,1], and defines a
positive Gaussian quadrature measure matching degrees 0 through 2n-1.
Proof: multiplication compression is self-adjoint in the norm metric;
polynomial division by pi_n and orthogonality give Gaussian exactness.
The implementation replays every required moment using m_0*(K^k)_00.
Reference: https://dlmf.nist.gov/3.5 (Gaussian quadrature).

For G(t)=integral (1-t*x)^(-1) dnu and G_n(t) the quadrature resolvent,
D_n(t)=t^n*pi_n(1/t)=det(I-t*K). The numerator is the first n
coefficients of D_n(t)*sum m_j*t^j. Replay checks coefficients through
2n-1, giving a possibly degree-defective [n-1/n] Pade approximation.
For 0<t<1, (pi_n(1/t)^2-pi_n(x)^2)/(1-t*x) is a polynomial of degree
<=2n-1. Exact quadrature yields G-G_n=t^(2n)/D_n(t)^2 times the integral
of pi_n(x)^2/(1-t*x). Thus when h_n is available, the error is between
h_n*t^(2n)/D_n(t)^2 and that quantity divided by 1-t. A second bound
m_0*t^(2n)/(1-t) follows from moment matching and all moments of both
measures being in [0,m_0]. It remains valid without h_n. The exact
identity gives nonnegative error; t=0 is exact. All bounds apply to
every positive representing measure of the supplied finite prefix.
For an infinite feasible sequence with positive Hankel norms, quadrature
measures converge weakly by polynomial density, and the Jacobi operator
is a positive contraction unitarily equivalent to multiplication by x
on L^2(nu). Positivity alone does not identify an actual Xi measure or
establish trace-class multiplicity quantization.

Reference budgets: moment order <=32; quadrature order 1..16; exact
real rational data; real t in [0,1). Rank exhaustion is rejected and
requires the flat recovery path. No actual Xi evaluation or Lean replay.
Baseline 551 tests, 549 ordinary passes, two expected failures. Focused
10/10 passed. Expanded 561 tests, 559 ordinary passes, two historical
expected failures, zero unexpected failures. Legacy archive unchanged.
