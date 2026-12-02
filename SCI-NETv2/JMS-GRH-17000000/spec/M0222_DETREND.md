# M0.222 — Affine detrending and overlapping reconstruction
Creator / Originator: James Marcelle Shackelford | TrillionGDP (attribution only).
NOT_CERTIFIED. All execution gates remain closed.

D(X)=inf_(a,b) integral_X^(2X) |M(x)-a-bx|^2 dx.
The M0.219 hyperbola decomposition implies D(X) is identically
the detrended energy of R_Q on that interval (U=floor(sqrt(2X))).
All other terms are affine. No separate bound on P_U or M(U)^2
is needed IF the detrended estimate and reconstruction are established.

Reconstruction lemma: let f be real locally square integrable with f(x)=o(x),
and suppose inf_(a,b) integral_X^(2X)|f-a-bx|^2=O(X^(1+2 beta))
for all large X, for some fixed 0<beta<1. Set X_k=(3/2)^k,
I_k=[X_k,2X_k], L_k=a_k+b_k x the unique optimal affine fit.
On J_k=I_k intersect I_(k+1) of length X_k/2,
||L_(k+1)-L_k||_2^2 <= 2(D(X_k)+D(X_(k+1))).
For any affine p=a+bx on an interval of length w and center m,
||p||^2=w(a+bm)^2+w^3 b^2/12.
Thus |b|^2<=12||p||^2/w^3 and
|a|^2<=(1/w+12m^2/w^3)||p||^2 by Cauchy-Schwarz.
Apply to the differences: |b_(k+1)-b_k|=O(X_k^(beta-1)),
|a_(k+1)-a_k|=O(X_k^beta). The first series converges absolutely
to a limiting slope b_inf, with |b_k-b_inf|=O(X_k^(beta-1));
the second summed from k=0 gives |a_k|=O(X_k^beta).
Hence ||f-b_inf*x||^2 on I_k is O(X_k^(1+2 beta)).
Since f=o(x), the same norm divided by X_k^3 tends to
(7/3)*b_inf^2, forcing b_inf=0. Summing the overlapping cover
then gives integral_1^Y |f|^2=O(Y^(1+2 beta)).

The unconditional prime number theorem gives M(x)=o(x).
Consequently RH iff D(X)=O_eps(X^(2+eps)) for every eps>0:
forward by classical Mertens bound, reverse by the lemma with
beta=(1+eps)/2 for 0<eps<1, then the M0.215 energy criterion.
The detrended estimate is UNPROVED. No novelty claim.
Reference for classical Mertens equivalence:
https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/on-a-mertenstype-conjecture-for-number-fields/B01C7628DF4D57CAE8410901FD6A9321

Exact projection on an interval of length N and center m:
for piecewise constant unit-cell values f_i, M0=sum f_i,
M1=sum f_i*(i+1/2-N/2), energy=sum f_i^2 (i=0,...,N-1).
b=12 M1/N^3, a=M0/N-bm, residual=energy-M0^2/N-12 M1^2/N^3.
The exact rational reference also bounds squared coefficient differences
on overlaps, conditional on the supplied squared-error premises.

Without f=o(x), detrending cannot exclude a linear drift:
f(x)=floor(x) has D(X)<=X but raw energy of order X^3.
This is synthetic and not a counterexample to RH.

Reference limit 512 cells. Local baseline 341 tests, 339 passes,
two expected failures, no unexpected. Updated 349 tests, 347 passes,
two expected failures, no unexpected; eight new synthetic tests.
No production Mobius workload, Xi evaluation, Lean verification,
independent acceptance, universal RH/GRH proof or certified artifacts.
