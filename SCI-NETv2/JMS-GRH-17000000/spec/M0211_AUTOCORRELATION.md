# M0.211 — Multiplicative autocorrelation and Gram conditioning
Creator / Originator: James Marcelle Shackelford | TrillionGDP (attribution only).
NOT_CERTIFIED. No gate change.

For phi_n(x)=frac(1/(nx)), M_mn=<phi_m,phi_n>=A(m/n)/m where
A(lambda)=integral_0^infinity frac(u)frac(lambda*u) du/u^2.
See Baez-Duarte, Balazard, Landreau and Saias, https://arxiv.org/abs/math/0306251 .
A(lambda)=lambda A(1/lambda), and M_km,kn=M_mn/k.
The normalized Gram K_mn=sqrt(mn)M_mn=kappa(log m-log n),
kappa(t)=exp(-t/2) A(exp(t)).
Mellin Plancherel gives kappa(t)=integral exp(-ivt) dnu(v), where
dnu(v)=|zeta(1/2+iv)|^2 dv/(2*pi*(1/4+v^2)).
The measure is finite since phi_1 is in L2. Hence kappa is continuous.
The vector (e_N-e_(N-1))/sqrt(2) has Rayleigh quotient
A(1)-kappa(log(N/(N-1))) tending to zero. Therefore the smallest
eigenvalue of K_N tends to zero even after diagonal normalization.
Finite positive definiteness is not uniform coercivity. No assertion
that poor conditioning disproves the approximation criterion.

For positive integers m,n, f(u)=frac(u/m)frac(u/n) is nonnegative,
bounded by 1, periodic with P=lcm(m,n). Its mean is
mu=1/4+gcd(m,n)^2/(12mn).
Proof: put g=gcd(m,n), a=m/g,b=n/g and u=g(k+t), 0<t<1.
For 0<=k<ab the residues k mod a and k mod b vary independently
by the Chinese remainder theorem. Averaging gives
((a-1)/2+t)((b-1)/2+t)/(ab); integrating t from 0 to 1 gives mu.
For cutoff L>0, each interval [L+jP,L+(j+1)P] has unweighted mass
mu P. Bounding u^-2 at endpoints and comparing the decreasing series
to integrals gives
mu/(L+P) <= integral_L^infinity f(u)du/u^2
<= min(1/L, mu*(1/L+P/L^2)).
On integer cells below L, f is a quadratic, integrated exactly on
rational subintervals and bounded using the endpoints of u^-2.
The initial interval (0,1) contributes exactly 1/(mn).

Reference tests cover small actual basis-pair formulas only, not a
large Gram assembly, optimized mollifier, or certified artifact workload.
Limits: m,n<=32, integer cutoff<=512, subdivisions<=16.
cell_mass is an internal arithmetic helper assuming a valid cell.
Baseline reproduced: 253 tests, 251 passes, two expected failures.
Updated local suite: 261 tests, 259 passes, two expected failures,
zero unexpected failures. Eight new tests. No Xi coefficient evaluation,
Lean build, independent acceptance or RH/GRH proof.
