# M0.250 — Even cumulant identities and a log-concavity obstruction
Project originator: James Marcelle Shackelford | TrillionGDP.
NOT_CERTIFIED. Independent gates remain closed.

For an even normalized kernel with analytic characteristic function, let
mu_(2n) be its raw even moments and kappa_(2n) its even cumulants.
F(z)=sum (-1)^n mu_(2n) z^n/(2n)! gives spectral logarithmic derivative
coefficients p_n=(-1)^(n+1) n kappa_(2n)/(2n)!. The cumulant recurrence
kappa_(2n)=mu_(2n)-sum_(j=1)^(n-1) binom(2n-1,2j-1) kappa_(2j) mu_(2n-2j)
is checked independently against M0.241's coefficient recurrence.
Necessary positivity gives kappa_4<=0 and 3 mu_2 kappa_6>=10 kappa_4^2.
These are not sufficient for the universal Xi criterion.

Counterexample: normalized density (k+1)/2*(1-|x|)^k on [-1,1], k>=1.
It is strictly log-concave in the interior, with even moments
(2n)!(k+1)!/(2n+k+1)!. Its squared-variable entire transform has order
at most 1/2. For k>=3, p_2 has sign of 8-k-k^2, so is negative.
At k=3, mu_2=1/15, mu_4=1/70, kappa_4=1/1050, p_2=-1/12600.
Thus positive even strictly log-concave compactly supported kernels
and the entire order bound alone do not establish spectral positivity.
This does not contradict more restrictive kernel theorems. A Gaussian
has p_2=p_3=...=0 and positive p_1; its measure in the logarithmic
resolvent is at zero, and its squared-variable transform has order 1.

Reference engine accepts exact rational even moment prefixes up to raw
order 64, with positive variance. It checks finite Hausdorff differences
and exact truncated feasibility, not existence of the input kernel or
universal positivity. Only synthetic fixtures evaluated. No actual Xi,
Lean replay or independent gate approval.

Initial baseline: 110 tests executed, 55 import errors. Restored available
M0.180 archive without overwriting files. Recovered baseline: 562 tests,
two historical expected failures and one provenance setUpClass error.
Missing M0.191 tests and M0.225 fixtures prevented full replay.
Focused 8/8 passed. Expanded 570 tests, two expected failures and one
unchanged provenance setup error. Full regression is incomplete.
