# M0.250 — Kernel cumulants and a strict log-concavity obstruction
Project originator: James Marcelle Shackelford | TrillionGDP.
NOT_CERTIFIED. Independent gates remain closed.

For a normalized symmetric kernel with even moments mu_(2n), the
cosine transform in squared variable is F(z)=sum f_n z^n with
f_n=(-1)^n mu_(2n)/(2n)!. Define -F'/F=sum_(n>=1) p_n z^(n-1).
Then p_n=-n*f_n-sum_(i=1)^(n-1) f_i*p_(n-i). Equivalently,
p_n=(-1)^(n+1)*n*kappa_(2n)/(2n)! for the even cumulants.
Reference for the Xi theta kernel: Dan Romik, The Riemann xi function
and its orthogonal polynomial expansions, https://www.math.ucdavis.edu/~romik/data/uploads/papers/riemannxi.pdf

Counterexample: g_k(u)=(k+1)/2*(1-|u|)^k for |u|<=1, zero outside,
integer k>=1. This even density is strictly log-concave on its open
support, and its squared-variable cosine transform has entire order
at most 1/2 by |F(z)|<=exp(sqrt(|z|)). Beta integration yields
mu_(2n)=(k+1)!*(2n)!/(k+2n+1)!. Put A=k+2. Then
p_2=(-A^2+3A+6)/(A^2*(A+1)^2*(A+2)*(A+3)), negative iff k>=3.
At k=3, mu_2=1/15, mu_4=1/70, p_1=1/30, p_2=-1/12600.
A positive trace-class determinant would require p_2=tr(T^2)>=0.
Thus positivity, symmetry, strict log-concavity and order <=1/2 do
not jointly imply the desired determinant representation.

Even smoothness does not repair this implication. For 0<eps<1, let
h_eps(u)=(1-sqrt(u^2+eps^2))^3*exp(-eps/(1-eps^2-u^2)) inside
|u|<sqrt(1-eps^2), and zero outside. Normalize to unit mass. The
logarithm is strictly concave on its interior: sqrt(u^2+eps^2) is
strictly convex, log is increasing and concave on positive arguments,
and (1-eps^2-u^2)^(-1) is convex. The exponential cutoff makes the
extension C-infinity. Dominated convergence as eps tends to zero
preserves the limiting moments of g_3 and hence p_2<0 for sufficiently
small eps. Compact support again gives order <=1/2. This is an
existence argument, not a numerical bound on eps.

The actual Xi-specific all-order Hausdorff inequalities remain an
unresolved project proof obligation. Synthetic models cannot establish
those inequalities. The implementation checks the cumulant recurrence
against the log-derivative recurrence using rational arithmetic, and
verifies the shape threshold for k=1..128; moment order 1..64.
No actual Xi evaluation or production computation is performed.

Observed focused run: 10/10 passed. Initial workspace missing archived
source dependencies; restored available M0.180 archive without overwrite.
Restored baseline: 562 tests, two expected failures and one setup error
(missing pinned upstream Lean file). Expanded: 572 tests, two expected
failures and the same setup error. Seventeen historical tests are absent
or blocked relative to the last reported 579-test baseline. No clean
full-suite replay, Lean replay, independent approval or certification.
