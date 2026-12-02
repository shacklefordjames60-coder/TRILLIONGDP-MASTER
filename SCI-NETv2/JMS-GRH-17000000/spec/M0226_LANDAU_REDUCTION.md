# M0.226 — Analytic reduction of external RH proof
Creator / Originator: James Marcelle Shackelford | TrillionGDP (project attribution only).
External proof: Levent Alpöge with Claude; shortened edition by Luke Sernau and collaborators.
NOT_CERTIFIED. Independent project gates remain closed.

Sources checked 2026-12-01:
https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf (Rubinstein, v1.5.7, 2026-11-29, Sections 2–4, 9–10)
https://math.mit.edu/~drew/shortgrh/ (external kernel checks)
https://leanprover-community.github.io/blog/posts/riemann-hypothesis/
https://arxiv.org/abs/2611.38136 (Liu written exposition, not fully reviewed)
https://hexagonmath.org/2611.01236v1 (additional exposition)
Pinned external revision as in M0.225.

Let Q=18480, d a prime congruent to 9239 mod Q, chi_d the Legendre character.
S_d(y)=sum_(n<=y,n=1 mod Q) Lambda(n)(1-chi_d(n))(1/n-1/y).
R_d(y)=S_d(y)-log(y)/phi(Q)-c_d with constant chosen to remove the pole at 1.
A_d(s)=sum_(n=1 mod Q) Lambda(n)(1-chi_d(n))/n^s.
By character orthogonality A_d(s)=sum_(psi mod Q) [(L'/L)(s,psi chi_d)-(L'/L)(s,psi)]/phi(Q).
Integrating the smoothing kernel gives n^(-s)/(s(s-1)) for Re s>1.
Phi_d(s)=integral_1^infty R_d(y)y^(-s)dy
=A_d(s)/(s(s-1))-1/[phi(Q)(s-1)^2]-c_d/(s-1).
At a strip zero rho the residue is (N(rho)-N_d(rho))/[phi(Q)rho(1-rho)].
Counts refer to total multiplicities in the two character families.
These algebraic identities are reconstructed from the published analytic reduction.

For 1/2<beta<1 suppose R_d(y)<=y^(beta-1) eventually and the twisted
family has no zeros in Re s>=beta, |Im s|<=H. Then the Mellin transform
of the eventual nonnegative function y^(beta-1)-R_d(y) is
1/(s-beta)-Phi_d(s) plus an entire term. If its abscissa of convergence
were above beta, Landau's theorem would force a real singularity.
Any real pole there would have nonpositive residue, since the twists
have no zeros there, and Phi is analytic at 1 and to its right.
This contradicts positivity of the integral at a simple real pole.
The transform thus converges in Re s>beta, excludes poles of Phi there,
and excludes untwisted zeros in the box, where N_d=0.
Selecting d via the external zero-density theorem and using the
external one-sided estimate proves RH, with functional equation symmetry.
The same analytic reduction with the enlarged modulus covers Dirichlet GRH.
The zero-density theorem and arithmetic theta-lift estimates are not
independently proved or kernel-replayed here.

The source outline reports a bound with principal error proportional
to (log b)^6/m, m>=sqrt(x), log b<=2*x^eta; choose 6*eta<eps and
eta<1/100. Remaining errors are handled in the cited proof.
The reference verifies only this rational exponent budget, conditional
residue arithmetic, and prime-power weights. Synthetic counts are not
measured zero multiplicities. No new unconditional prime estimate is claimed.
Gram determinants of arithmetic theta-lift vectors are not identical
to the earlier JMS-GRH numerical Xi matrices.

Observed local regression baseline 375 tests (373 passed, 2 expected failures),
updated 383 tests (381 passed, 2 expected failures, zero unexpected).
Eight new tests. No actual Xi computation, production prime sum,
local Lean replay, independent project approval, or certified artifacts.
