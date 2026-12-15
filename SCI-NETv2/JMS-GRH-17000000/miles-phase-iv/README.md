# JMS-GRH-17000000 — Phase IV / JS-ORC-001
Research attribution: JShackleford (project module, not a claim of novelty of classical Landau theory).

## Mathematical reduction
For x>=1 let R(x)=sum_{n<=x} Lambda(n)(x/n-1)-x(log x-1-gamma_E) and T(x)=(1/x) integral_x^{2x} R(t) dt. For Re(s)>1, M_R(s)=integral_1^infinity R(x)x^(-s-1)dx equals -zeta'(s)/(s(s-1)zeta(s))-1/(s-1)^2+(1+gamma_E)/(s-1). The Laurent expansion at 1 cancels both principal terms. A zero rho in Re(s)>1/2 yields residue -m/(rho(rho-1)).
By t=v*x and Fubini, M_T(s)=M_R(s) * (2^(s+1)-1)/(s+1) - E(s), where E(s)=integral_1^2 v^s integral_1^v R(t)t^(-s-1)dt dv is entire. The multiplier has no zeros for Re(s)>1/2. Hence all such poles survive.

Assume for each epsilon>0 there are C>0 and X>=1 with T(x)<=C*x^(1/2+epsilon) for all x>=X. Let a=1/2+epsilon and H(x)=C*x^a-T(x)>=0 on [X,infinity). Its Mellin transform initially converges for sufficiently large real part (elementary polynomial growth) and is meromorphic by the formula above, differing from -M_T(s) by C*X^(a-s)/(s-a) and an entire function. It is analytic at every real s>a: zeta is nonzero on the positive real axis except for its pole at 1 (which cancels); for 0<s<1 this follows from the positive alternating eta series and 1-2^(1-s)<0. Landau's theorem implies the abscissa of convergence is <=a, since otherwise the nonnegative transform would have a singularity at that real abscissa. If the abscissa is -infinity the conclusion is immediate. Consequently M_T is holomorphic on Re(s)>a, excluding zeros there. Since epsilon was arbitrary, reflection proves RH. Conversely RH gives psi(x)-x=O(sqrt(x)log^2 x) by the classical explicit formula; the centered ramp is R(x)=-x integral_x^infinity (psi(t)-t)/t^2 dt, using the prime number theorem with its classical remainder and the Laurent expansion of -zeta'/zeta at 1. This yields T(x)=O(sqrt(x)log^2 x). Thus the one-sided criterion is equivalent to RH. The global arithmetic premise has NOT been established by this project.

## Exact finite formula
T(x)=sum_{n<=2x} Lambda(n) w_x(n)-x*(3/2 log x+2 log 2-9/4-3/2 gamma_E), with w_x(n)=3x/(2n)-1 if n<=x, (2x-n)^2/(2nx) if x<n<=2x, else zero. This follows by integrating the ramp kernel. The verifier uses a 10^20 integer lattice, 24 atanh terms with a geometric remainder, directed harmonic bounds H_M-log M-1/M<gamma_E<H_M-log M at M=10^6, and two independent sieve implementations. All rounding bounds are integer arithmetic; JSON normalized decimals are display only. The 8 tested dyadic coordinates x=2^10,...,2^17 satisfy T(x)<0.06 sqrt(x). All 2,137 exact kernel identity tests passed. No continuous-domain inequality follows from these isolated samples.

## Parent and reproduction
Phase III: 8/8 SHA-256 entries verified, ZIP CRC passed, filtered.py replay byte-identical. Phase IV: python ramp.py > replay.json; cmp results.json replay.json; sha256sum -c SHA256SUMS. Uses standard library only. No new zeros were isolated, no Lean theorem compiled, no all-scale certificate was obtained. The external formal proof is separate from this project.

## References
Landau transform singularity theorem: https://mathworld.wolfram.com/LandausOscillationTheorem.html
M. Rubinstein, expository roadmap and external proof verification records: https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/
