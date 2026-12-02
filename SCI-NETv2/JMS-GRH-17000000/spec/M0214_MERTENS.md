# M0.214 — Mertens cancellation and shifted-zero obstruction
Creator / Originator: James Marcelle Shackelford | TrillionGDP (attribution only).
NOT_CERTIFIED. All gates remain closed.

If an externally established bound |M(t)|<=C*t^theta holds for t>=X,
partial summation gives |sum_(n>X) mu(n)n^(-s)|
<=C X^(theta-sigma)(1+|s|/(sigma-theta)) for sigma=Re s>theta.
The rational reference chooses X=base^denominator(sigma-theta) and
uses |s|<=sigma+|Im s|. The known unconditional subexponential
saving from X does not imply a fixed power bound below exponent one.
No RH-dependent Mertens estimate is assumed.

Let h_eta=-sum_(n>=1) mu(n)n^(-eta) frac(1/(nx)), eta>0, pointwise
as in M0.213. Mellin integration and absolute summation are justified
for 0<sigma<1 and sigma+eta>1: each absolute Mellin integral of phi_n
scales as n^(-sigma), and sum n^(-sigma-eta) converges.
Hence Mellin(h_eta)(s)=zeta(s)/(s*zeta(s+eta)).
The exact x>1 tail h_eta=-1/(x*zeta(1+eta)) gives
L_eta(s)=integral_0^1 h_eta(x)x^(s-1) dx
=zeta(s)/(s*zeta(s+eta))+1/((1-s)*zeta(1+eta)).
If h_eta is in L2(0,1), Cauchy-Schwarz and local domination give a
holomorphic Mellin transform on sigma>1/2. The displayed identity
then extends meromorphically to 1/2<sigma<1, and all ratio poles
there must be removable.

If a hypothetical zero rho=beta+i*gamma has 1/2<beta<1,
and eta<beta-1/2, square integrability forces zeta(rho-eta)=0.
For a sequence of distinct positive eta_j tending to zero this
contradicts isolation of zeros. Thus existence of such an L2
sequence implies RH. No uniform bound or convergence of the norms
is required. Conversely if RH is false, all sufficiently small
positive eta have h_eta outside L2, since rho is isolated.
Fatou gives liminf_N ||h_(eta,N)||^2=infinity for each such fixed eta.
This does not establish divergence for the varying diagonal in M0.213.

If square integrable, |L_eta(s)|^2 <= ||h_eta||^2/(2*sigma-1).
With externally justified l<=|zeta(s)| and u>=|zeta(s+eta)|>0,
the reverse triangle inequality gives
||h_eta||^2 >= (2*sigma-1)*max(0,l/((sigma+|t|)*u)
-1/max(1-sigma,|t|))^2. The bound also holds trivially for infinite
energy. The reference performs no zeta evaluations or premise checks.
Related literature: https://arxiv.org/abs/math/0202141 and
https://arxiv.org/abs/math/0504402 . No novelty claim.

Observed baseline: 277 tests (275 passes, two expected failures).
Updated: 285 tests, 283 passes, two expected failures, no unexpected
failures; eight synthetic arithmetic fixtures. No actual Xi evaluation,
production mollifier workload, Lean build, independent acceptance,
universal proof or certified artifacts.
