# M0.223 — Integrated midpoint differences and affine coercivity
Creator / Originator: James Marcelle Shackelford | TrillionGDP (attribution only).
NOT_CERTIFIED. All execution gates remain closed.

For a real L2 function f on I=[X,2X], define D=inf_(a,b)||f-a-bx||_2^2
and A=integral_(0<=h<=X/2) integral_(X<=x<=2X-2h)
|f(x+2h)-2f(x+h)+f(x)|^2 dx dh.
By changing endpoints u=x,v=x+2h, A is one quarter of the
double integral over I x I of |Tf(u,v)|^2, where
Tf(u,v)=f(u)+f(v)-2f((u+v)/2). Rescale to the unit interval.
The midpoint density is at most 2. Applying the three-term squared
triangle bound to f minus its affine projection gives A<=15XD/2.

For the reverse inequality on [0,1], Kf(u)=4 integral_(u/2)^((u+1)/2)
f(t)dt is compact (bounded square-integrable kernel).
For mean-zero f, integral_0^1 Tf(u,v)dv=f(u)-Kf(u), so
||f-Kf||_2<=||Tf||_2. The kernel of T consists of affine functions:
if Tf=0 almost everywhere, integration gives f=Kf-mean(f), hence
a continuous representative; the midpoint identity then holds
everywhere by continuity, which forces affinity. T is bounded
by the preceding density estimate. If there were no positive lower
bound for ||Tf||_2 on unit vectors orthogonal to affine functions,
compactness of K and ||f-Kf||_2->0 would give a strongly convergent
subsequence with unit norm limit in both ker T and its orthogonal
complement, a contradiction. Scaling back gives A>=c X D for
some absolute c>0. No explicit numerical value for c is obtained.
This is a derived approximation inequality, not a novelty claim.

For f=M(x), the second difference equals the difference of adjacent
Mobius interval sums. By M0.222, RH iff A(X)=O_eps(X^(3+eps))
for every eps>0. The required arithmetic estimate is NOT proved.
Classical Mertens criterion: https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/on-a-mertens-type-conjecture-for-number-fields/B01C7628DF4D57CAE8410901FD6A9321 .
A single fixed shift is insufficient for general functions: periodic
non-affine functions with that period are in the fixed-shift kernel.

Exact finite integration: for unit-cell step values v_i, each pair
of endpoint cells i<j contributes half the integral of the squared
midpoint difference. If i+j is even, the midpoint lies in cell
k=(i+j)/2 almost everywhere. Contribution (v_i+v_j-2v_k)^2/2.
If i+j is odd, midpoint cells k=floor((i+j)/2), k+1 have equal
area, giving the sum of the two squares divided by four.
Equal endpoint cells contribute zero. Reference limit 512 values.
Synthetic arithmetic fixtures only; no production Mobius workload.

Observed baseline: 351 tests, 349 passes, two expected failures.
Updated: 359 tests, 357 passes, two expected failures, no unexpected.
Eight new tests. No actual Xi evaluation, Lean build, independent
acceptance, universal RH/GRH proof or certified artifacts.
