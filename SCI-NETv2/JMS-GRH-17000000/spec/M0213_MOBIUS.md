# M0.213 — Mobius approximation and local convergence
Creator / Originator: James Marcelle Shackelford | TrillionGDP (attribution only).
NOT_CERTIFIED. All gates remain closed.

Let h_(eta,N)=-sum_(n<=N) mu(n)n^(-eta) frac(1/(nx)).
For eta>0, expanding the fractional part yields the pointwise limit
h_eta=sum_(n<=1/x) mu(n)n^(-eta) floor(1/(nx))-1/(x*zeta(1+eta)).
The identity sum_(n<=y) mu(n) floor(y/n)=1 for y>=1 follows from
sum_(n|k) mu(n)=1 if k=1 and zero otherwise. Therefore h_eta tends
pointwise almost everywhere to chi_(0,1) as eta decreases to zero.
This does not establish L2 convergence. Related established literature:
https://doi.org/10.1155/S0161171202013248 and https://arxiv.org/abs/math/0202141 .

Since ||phi_n||^2=||phi_1||^2/n<=2/n by direct integration bounds,
the L2 tail is at most sqrt(2)*N^(1/2-eta)/(eta-1/2) for eta>1/2.
This proves absolute convergence in L2 only in that parameter region.
For eta=1/2+1/q and N=B^q the squared majorant is 2q^2/B^2.

An explicit finite diagonal avoids presuming L2 convergence for fixed
small eta: eta_j=1/j, N_j=j^(2j), j>=2. For x>=1/K and N_j>=K,
the finite floor sum already contains all terms. The omitted absolutely
convergent reciprocal-zeta sum has magnitude <=N_j^(-eta_j)/eta_j=1/j.
Also 1/zeta(1+eta_j)<=eta_j by the integral lower bound on zeta.
On 1/K<=x<1, use 1-n^(-eta)<=eta log n, floor(1/(nx))<=1/(nx)
and sum_(n<=K) 1/n<=1+log K. Thus
|h_(eta_j,N_j)-1| <= (2+log K*(1+log K))/(jx).
For x>1, |h_(eta_j,N_j)|<=2/(jx).
Integration gives local squared error at most
[(K-1)*(2+L*(1+L))^2+4]/j^2 for log K<=L.
The exact reference uses L=ceil(log2 K).
For each fixed K this tends to zero unconditionally.
To establish global L2 convergence for this diagonal it is necessary
and sufficient to prove lim_(K->infinity) limsup_(j->infinity)
integral_0^(1/K) |h_(eta_j,N_j)|^2 dx=0. Such a bound would imply RH
by Baez-Duarte, but has not been proved. No converse specific to this
diagonal schedule is asserted.

Small Mobius arithmetic fixtures only, not a production mollifier
or Xi workload. Reference limits: sieve 512, j,q<=64, K<=4096,
B<=1024; no summation to the potentially enormous N_j is executed.
Observed baseline 269 tests, two expected failures. Updated 277 tests,
275 passes, two historical expected failures, zero unexpected failures.
No Lean verification, independent acceptance, gate approval, universal
RH/GRH proof or certified artifacts.
