# M0.204 — Coefficient-growth and derivative-tail bounds
NOT_CERTIFIED. No change in gate authorization.

Let H(w)=xi'(1/2+w)/xi(1/2+w), w=(1+z)/(1-z), and G(z)=H(w).
Platt and Trudgian (https://doi.org/10.1112/blms.12460) prove RH to
height T=3*10^12. For any hypothetical right-half-plane zero
w*=delta+i gamma, 0<delta<1/2 and |gamma|>T.
Its mapped pole satisfies |z*|^2=1-4 delta/((1+delta)^2+gamma^2)
>1-2/T^2. Thus G is analytic in |z|<sqrt(1-2/T^2). Cauchy-Hadamard
gives limsup |a_n|^(1/n)<=(1-2/T^2)^(-1/2), not the required <=1.
For T>=2, the rational majorant 1+2/T^2 is valid since
(1+q)^2(1-q)>=1 for 0<=q=2/T^2<=1/2.

For normalized zeta derivatives at s=3/2, the absolute tail beyond
N=4^q is bounded by the integral of (log x)^j/(j! x^(3/2)).
The integrand is nonincreasing for log x>=2j. q>=max(1,2j)
ensures this because log 4>1. After v=log x and repeated integration
by parts the integral is N^(-1/2) sum_{l=0}^j
2^(l+1)*(log N)^(j-l)/(j-l)!. Since log N<2q, substituting gives
the rational upper bound in normalized_derivative_tail.
This controls truncation error, not the cancellations in the logarithmic
derivative or Cayley transformation. It is not an actual Xi evaluation.

Regression and scope: 207 tests, 205 passes, two legacy expected failures,
zero unexpected failures. Only eight new arithmetic fixtures were added.
No independent review, Lean build, actual xi coefficient evaluation,
universal proof, workload authorization or certified artifacts.
