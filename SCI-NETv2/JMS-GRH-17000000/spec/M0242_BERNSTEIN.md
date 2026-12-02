# M0.242 — Bernstein measure reconstruction and spectral multiplicities
Project originator: James Marcelle Shackelford | TrillionGDP.
NOT_CERTIFIED. Independent gates remain closed.

For a finite positive measure nu on [0,1] with moments m_k, define
w_j=binom(N,j) sum_r (-1)^r binom(N-j,r) m_(j+r), 0<=r<=N-j.
These are nonnegative binomial mixture weights with sum m_0. The measure
nu_N=sum_j w_j delta_(j/N) is coupled to nu by J|x~Bin(N,x).
The integrated squared displacement is V=(m_1-m_2)/N. Cauchy-Schwarz
bounds the Lipschitz test-function error by Lip(g)*sqrt(m_0 V), at most
m_0 Lip(g)/(2 sqrt(N)). For all 0<=k<=N the exact factorial moment
sum_j (j)_k w_j=(N)_k m_k verifies reconstruction consistency.
For a closed interval [a,b] and h>0, let inner=[a+h,b-h] intersect [0,1]
(empty if reversed) and outer=[a-h,b+h] intersect [0,1]. Chebyshev's
inequality bounds the measure of displacement >=h by V/h^2. Thus
max(0,nu_N(inner)-V/h^2)<=nu([a,b])<=min(m_0,nu_N(outer)+V/h^2).
If nu is a Fredholm spectral measure sum lambda_j delta_(lambda_j/c),
with multiplicities included, c>0 and a>0, its eigenvalue count K in
[a,b] satisfies ceil(L/(cb))<=K<=floor(U/(ca)), where L,U bound the
interval mass. An empty integer range excludes that spectral model
conditional on the supplied moments and support scale.
Finite nonnegative weights, even with the variance bound, do not imply
existence of a representing measure: (1,1/4,1/32) passes these checks
but violates m_0 m_2>=m_1^2. The implementation explicitly leaves
representing-measure and spectral correspondence verification false.
Reference context: https://arxiv.org/abs/2307.11533 .
Exact rational prefix order 2 through 128; finite reference models only.
Baseline 503 tests, 501 ordinary passes, two expected failures. Initial
new fixture (1,1/2,1/8) correctly rejected by the variance check; replaced
with the above finite counterexample. Initial failed logs retained.
Final focused run 8/8 passed. Expanded 511 tests, 509 ordinary passes,
two historical expected failures, zero unexpected failures. No legacy
patch applied, actual Xi evaluation, Lean replay or independent approval.
