# M0.221 — Exact local interference and coherent-band obstruction
Creator / Originator: James Marcelle Shackelford | TrillionGDP (attribution only).
NOT_CERTIFIED. All execution gates remain closed.

For finite Fourier sums the local kernel on [X,2X] is
K(lambda,nu)=X exp(3 pi i X(lambda-nu)) sinc(pi X(lambda-nu)).
It is a PSD Gram kernel; individual off-diagonal terms need not be
positive. Infinite expansions are interpreted as L2 limits of finite
Fourier sums over a common period, then restricted to the local interval.

For real rational c_q, R(x)=sum_(q<=Q)c_q (frac(x/q)-1/2).
On each unit cell [n,n+1), R(n+t)=v_n+s*t,
s=sum c_q/q, v_n=R(n). At the next integer the jump is
v_(n+1)=v_n+s-sum_(q|n+1)c_q. For an arbitrary subcell of width w
and one-sided endpoint values a,b, the exact squared integral is
w*(a^2+ab+b^2)/3. Hence on integer endpoints A,B,
integral_A^B R^2 = sum_(n=A)^(B-1)(v_n+s/2)^2+(B-A)s^2/12.
No Fourier truncation, floating-point error or unknown harmonic tail
is needed for this finite reference calculation.

A sharper synthetic obstruction on the actual interval scale:
take Q a multiple of 16, c_q=1 for 7Q/8<q<=Q and zero otherwise.
For Q<=x<=17Q/16 and these q, 1<=x/q<=17/14<5/4.
Thus frac(x/q)-1/2<=-1/4, R(x)<=-Q/32, and
integral_Q^(2Q) R^2 >= Q^3/16384.
The period mass is at most 5Q/12 by M0.219. Therefore a uniform
local-to-period energy multiplier o(Q^2) is impossible for
general bounded coefficients at X=Q. This matches the order of
the general Montgomery-Vaughan separation factor. The example
does not use actual Mobius convolution coefficients and cannot
establish failure of their specific local estimate.

For the actual M0.219 coefficients, slope s=P_U^2 and
v_n=M(n)-2M(U)+n P_U^2-M(U)^2/2 in the specified hyperbola interval.
Substitution reproduces the same summatory arithmetic difficulty.
No universal local estimate is proved. A sufficient route remains
local R energy O_eps(X^(2+eps)) plus bounds on P_U and M(U)^2;
neither can be silently assumed.

Reference limit 64 supplied rational coefficients and interval
length 512. Tests use synthetic inputs and exact period cross-check.
Baseline 333 tests, 331 passes, two expected failures, 0 unexpected.
Updated 341 tests, 339 passes, two expected failures, 0 unexpected.
No production Mobius workload, actual Xi evaluation, Lean build,
independent acceptance, universal proof or certified artifacts.
