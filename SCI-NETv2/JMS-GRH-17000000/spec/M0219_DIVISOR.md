# M0.219 — Multiplicative decomposition and periodic arithmetic covariance

Creator / Originator: James Marcelle Shackelford | TrillionGDP (attribution only).
NOT_CERTIFIED. All gates remain closed.

Let A_U(n)=mu(n) 1_(n<=U), B_U=mu-A_U. By mu*1=delta_1,
mu=A_U+A_V-A_U*A_V*1+B_U*B_V*1. This is an established Vaughan-type
identity; see Green and Tao, Quadratic uniformity of the Mobius function,
https://www.numdam.org/item/10.5802/aif.2401/ .
Summing through X gives the two short Mertens prefixes, minus the double
floor sum with a<=U,b<=V, plus the double floor sum with a>U,b>V.
For (U+1)(V+1)>X the last sum vanishes.

For real x in [X,2X], X>=2, fix U=floor(sqrt(2X)).
Define P_U=sum_(a<=U) mu(a)/a, c_q=sum_(ab=q,a,b<=U) mu(a)mu(b).
With Q=U^2 and psi(t)=frac(t)-1/2,
M(x)=2M(U)-x P_U^2+M(U)^2/2+sum_(q<=Q)c_q psi(x/q).
The short Mertens term 2M(U) is O(sqrt(X)) trivially. The other terms
cannot be assumed negligible.

For real x uniformly distributed over a common period of q,r,
mean psi(x/q) psi(x/r)=gcd(q,r)^2/(12qr). This follows from CRT on
residues after writing x=g(k+t), g=gcd(q,r), 0<=t<1, and averaging
the centered factors independently conditional on t.
For real c_q and P=lcm(1,...,Q) the full-period mean square V is
sum_(q,r<=Q) c_q c_r gcd(q,r)^2/(12qr).
If D=max |c_q|, then V <= (D^2/12) sum_(d<=Q) H_floor(Q/d)^2
<= 5 Q D^2/12. The first bound uses gcd(q,r)^2<=sum_(d|q,d|r)d^2.
The second uses H_m<=1+log m and the decreasing-integral comparison
integral_0^Q (1+log(Q/t))^2 dt=5Q.
Since |c_q|<=tau(q)=O_eps(q^eps), V=O_eps(Q^(1+eps))
for every eps>0, after renaming eps. This is full-period energy,
NOT an estimate over [X,2X]. No novel theorem claim.

Counterexample to arbitrary interval transfer: for even Q, take
c_q=1 for Q/2<q<=Q, zero otherwise. For x in [Q/16,Q/8],
each selected psi(x/q)<=-1/4, so the local mean square is at least
Q^2/64 despite full-period mean square <=5Q/12.
These coefficients are synthetic, not the truncated Mobius convolution.
The true coefficients' arithmetic structure is essential to a stronger
local estimate. Neither that estimate nor the requisite P_U and M(U)^2
bounds is established by the full-period identity.

Reference limits: X<=128 for divisor fixtures, moduli<=512,
coefficient vector length<=64. Period covariance verified independently
by exact quadratic integration. No production workload or Xi evaluation.
Observed baseline 317 tests, two expected failures, zero unexpected;
updated 325 tests, 323 passes, two expected failures, zero unexpected.
No Lean build, independent acceptance, universal RH/GRH proof,
or certified artifacts.
