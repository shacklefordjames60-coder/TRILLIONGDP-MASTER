# M0.220 — Reduced rational frequencies and large-sieve obstruction
Creator / Originator: James Marcelle Shackelford | TrillionGDP (attribution only).
NOT_CERTIFIED. All gates remain closed.

For R_Q(x)=sum_(q<=Q)c_q psi(x/q), real coefficients, psi=frac-1/2,
group equal Fourier frequencies a/b in lowest terms, a nonzero integer,
b positive. T_b=sum_(k<=Q/b)c_(kb)/k. The coefficient is -T_b/(2 pi i a).
The exact period mass at reduced denominator b is
V_b=T_b^2 J_2(b)/(12 b^2), where J_2(b)/b^2=product_(p|b)(1-p^-2).
Indeed sum_(a>=1,gcd(a,b)=1)1/a^2=zeta(2)J_2(b)/b^2.
The sum over b agrees with the M0.219 covariance identity by
sum_(d|g) J_2(d)=g^2. All masses are nonnegative.

Distinct real reduced frequencies with denominators <=B are separated
by at least B^-2. The Montgomery-Vaughan mean-value inequality
(Hilbert's inequality, 1974) bounds the integral of the squared
low-denominator Fourier sum over any interval of length X by
(X+B^2)*sum_(b<=B)V_b. Finite truncation followed by L2 convergence
over the common period and restriction to a bounded interval justifies
the infinite harmonic expansion. The same argument for the complementary
band gives (X+Q^2)*sum_(b>B)V_b. The full norm is at most the sum
of these two upper-bound square roots, by the triangle inequality.
Reference: https://people.math.harvard.edu/~elkies/M229.09/kmv.pdf .
No claim that bands are mutually orthogonal on short intervals.

For D=max |c_q|, |T_b|<=D(1+log(Q/b)), hence low mass
<=B D^2(1+log Q)^2/12. For the truncated Mobius convolution
c_q=sum_(ab=q,a,b<=U) mu(a)mu(b), Q=U^2 asymptotic to X,
D=O_eps(Q^eps) for every eps>0. B=floor(sqrt X) therefore gives
low interval energy O_eps(X^(3/2+eps)), sufficient for that band.
The global separated-frequency bound is only O_eps(X^(3+eps)).

In fact the high-denominator mass cannot be negligible for the
actual coefficients. For distinct primes p,l in (3U/4,U],
b=p*l>Q/2, c_b=2, T_b=c_b since no multiple fits Q.
The factor J_2(b)/b^2>=9/16, so V_b>=3/16.
The prime number theorem supplies >>U^2/log^2 U distinct such products,
hence sum_(b>Q/2)V_b >> Q/log^2 Q. This is a full-period spectral
mass lower bound, not a local energy lower bound. In particular the
strategy of forcing the high-band period mass to O_eps(Q^eps) to
make the crude spacing bound sufficient cannot succeed.
A finer local estimate exploiting interference is still required.
The other arithmetic contributions in M0.219 also remain unresolved.

Reference limits: 64 coefficients, Jordan-ratio denominator 512.
Observed baseline 325 tests, 323 passes, two expected failures.
Updated 333 tests, 331 passes, two expected failures, zero unexpected.
Eight new synthetic tests. No production Mobius or Xi workload,
Lean verification, independent acceptance, universal proof or certified artifacts.
