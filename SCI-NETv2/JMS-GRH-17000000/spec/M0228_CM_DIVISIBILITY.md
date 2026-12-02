# M0.228 — Complex multiplication reference divisibility
Creator / Originator: James Marcelle Shackelford | TrillionGDP (project attribution only).
NOT_CERTIFIED. All independent gates remain closed.
External reference: Rubinstein, outline v1.5.7, 29 November 2026, sections 6–7.
https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf

Assume K=Q(sqrt(-d)) is disjoint from Q(zeta_q) and p is odd, inert and
prime to q. Frobenius on the p-integral generator ring agrees modulo p
with raising to p, by Euler's criterion and the characteristic-p binomial
identity. Its hth iterate gives alpha^(p^h)=F_p^h(alpha) mod p.
For odd h the embedding with fixed positive imaginary sqrt(-d) is
paired with -p^h tau modulo q, AND complex conjugation is necessary in
the exact complex coordinate identity:
sigma_tau(F_p^h(alpha))=overline(sigma_(-p^h tau)(alpha)).
Do not drop the conjugation for general coefficients.

Lemniscate model: s''=-2s^3, s(0)=0, s'(0)=1.
D x=y, D y=-2x^3 in Z[x,y]/(y^2-1+x^4). Write D^n x=P_n+y Q_n.
P_(n+1)=(1-x^4)Q_n'-2x^3 Q_n, Q_(n+1)=P_n'.
A_n=P_n(0)+Q_n(0) is integral. Analytic uniqueness gives s(iz)=i s(z)
so A_n=0 unless n=1 mod 4.
For odd p, D^p is a derivation modulo p. The recurrence gives D^p x=yP
with deg P<=p-1. Applying D^p to y^2=1-x^4 gives D^p y=-2x^3 P
in the fraction field, hence in the domain. Commuting D and D^p implies
(1-x^4)P'=0. Thus P is constant, equal to A_p modulo p.
For p=3 mod 4 this constant is zero; D^p sends the integral ring into
p times the ring. Iterating gives p^floor(n/p) divides A_n.
This is weaker than the sharper cited elliptic-function rate.
For the Gaussian polynomial norm, angular orthogonality and the gamma
integral give ||z^j||^2=j!, so ||A_n z^n/n!||^2=A_n^2/n!.
The model does not prove the actual coupled entire theta-function
valuation estimate, period comparison, or arithmetic Theorem A.

Observed focused suite: 8 tests, all passed. Full baseline incomplete:
initial missing historical module imports; restored absent files from
M0.180 archive without overwrite. Recovered baseline: 374 tests,
two expected failures, one provenance setUpClass error due to missing
upstream_m0225 fixtures. Expanded discovery: 382 tests, two expected
failures and the same fixture setup error. Do not report a successful
full regression or extrapolate historical totals.
Reference limits: derivative order 256, odd primes <=257,
quadratic Frobenius exponent h<=32. No production theta lifts,
actual Xi evaluation, local Lean replay, or certified artifacts.
