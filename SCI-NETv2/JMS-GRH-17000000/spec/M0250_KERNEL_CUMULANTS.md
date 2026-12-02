# M0.250 — Kernel cumulants and log-concavity obstruction
Project originator: James Marcelle Shackelford | TrillionGDP.
NOT_CERTIFIED. Independent gates remain closed.

For an even normalized density with an entire cosine transform F(z)
(using squared Fourier coordinate z), let mu_(2n)=E U^(2n) and kappa_(2n)
be its cumulants. The formal coefficient identity f_n=(-1)^n mu_(2n)/(2n)!
and the logarithmic derivative -F'/F=sum p_n z^(n-1) give
p_n=(-1)^(n+1)*n*kappa_(2n)/(2n)!. In particular p_1=mu_2/2,
p_2=(3 mu_2^2-mu_4)/12 and p_3=(mu_6-15 mu_2 mu_4+30 mu_2^3)/240.
A necessary mixed Hankel inequality p_1*p_3-p_2^2>=0 becomes
3 mu_2 mu_6+15 mu_2^2 mu_4-10 mu_4^2>=0.

For integer k>=1 the normalized density (k+1)/2*(1-|u|)^k on [-1,1]
is strictly log-concave on (-1,1), since log(1-|u|) is strictly concave
there (including the downward derivative jump at zero). Compact support
implies F has entire order at most 1/2 by |F(z)|<=exp(sqrt(|z|)). Its
moments are (k+1)!*(2n)!/(2n+k+1)!. At k=4, p_2=-1/10584; at k=2,
p_1=1/20, p_2=1/8400, p_3=-1/252000. If all zeros of F were positive,
the genus-zero Hadamard product would imply nonnegative p_n, a
contradiction. F(-R)>0 for R>=0, so a zero outside the positive axis is
nonreal in the squared coordinate. These examples disprove sufficiency
of strict log-concavity plus positivity plus the order bound, not RH.
They do not share all analytic properties of the actual theta kernel.
At k=1 the triangular density gives the squared sinc transform and
serves as a positive control. The code checks independent cumulant
and logarithmic derivative recurrences and bounded Hausdorff differences.
Exact rational prefixes through order 32; no measure realizability
claim for arbitrary supplied moments. No actual Xi quadrature or proof.
Reference for the Xi kernel normalization: https://www.mdpi.com/2073-8994/18/8/1283

Observed current reduced baseline: 562 tests run, two expected failures,
one provenance setup error (missing Statements.lean). Nine historical
M0.191 tests and eight M0.225 tests absent from this execution relative
to the previously reported 579-test suite. New focused tests: 9/9 pass.
Expanded reduced suite: 571 tests run, two expected failures, one setup
error. Do not describe the complete regression as passing. No archive
migration applied, no independent approval, no production artifacts.
