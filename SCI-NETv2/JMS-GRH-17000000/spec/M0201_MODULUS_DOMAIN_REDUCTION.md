# M0.201 — Modulus domain reduction and first-order obstruction

Creator / Originator: James Marcelle Shackelford | TrillionGDP.
Project attribution only. NOT_CERTIFIED; authorization remains disabled.

## Mathematical setting
Xi(z)=xi(1/2+iz) is real entire, even, order one, and Xi(0)>0.
Its canonical product can be grouped into real pairs and conjugate
quartets by the symmetry of its zeros and sum |rho|^-2 < infinity.
The evenness removes the linear exponential factor. Products converge
locally uniformly, as do derivatives. No RH assumption is made.

For Q(z)=(z-a)^2+b^2, write u=x-a. Then
|Q(x+iy)|^2=(u^2+b^2)^2+2(u^2-b^2)y^2+y^4.
Its y derivative is 4y(u^2+y^2-b^2).
Each real linear factor also has nonnegative squared-modulus derivative
for y>=0. Constants from normalization do not change signs.

Let T=3000000000000, using Platt and Trudgian's published verification
of RH through height T. Every hypothetical nonreal Xi zero a+ib
satisfies |a|>T and 0<|b|<1/2, by that theorem and the critical strip.
If y>=1/2, or if 0<y<1/2 and |x|<=T-sqrt(1/4-y^2), every grouped
factor has nonnegative squared-modulus derivative at x+iy. The product
rule and local uniform convergence give the same sign for Xi.
This is a derived domain reduction using an external established result,
not a new zero-height computation or independent acceptance.

Remaining region: 0<y<1/2, |x|>T-sqrt(1/4-y^2).
Global nonnegativity is equivalent to nonnegativity there, by the
preceding reduction. If a nonreal zero a+ib with b>0 exists, monotonicity
along the segment x=a, 0<y<b would force Xi to vanish on that segment,
contradicting the identity theorem. Conversely, RH gives nonnegative
derivatives via real-zero factors. Hence proving the remaining inequality
unconditionally is equivalent to RH, not a proof of it.

## First Laguerre inequality is insufficient
Take f(z)=(1-z^2)^2(1-z^2+z^4). It has f(0)=1 and transformed
polynomial f(i sqrt(w))=(1+w)^2(1+w+w^2) with positive coefficients
through its degree. Its nonreal roots are the four solutions of
z^4-z^2+1=0. With t=x^2,
(f')^2-f f''=2(t-1)^2 P(t),
P(t)=4t^5-7t^4+t^3+12t^2-9t+3.
For t>=1, set t=1+u:
P(1+u)=4u^5+13u^4+13u^3+13u^2+10u+4.
For 0<=t<1, set t=u/(1+u):
(1+u)^5 P(u/(1+u))=4u^5+10u^4+13u^3+6u^2+6u+3.
Both expressions are positive for u>=0. Thus the first Laguerre
inequality holds for every real x, yet the function has nonreal zeros.
The polynomial is a synthetic analytical obstruction, not Xi data.
The polynomial identities were checked with symbolic algebra locally.

## Literature and evidence
Sondow and Dumitrescu, A monotonicity property of Riemann's xi function
and a reformulation of the Riemann Hypothesis, https://arxiv.org/abs/1005.1104 .
Platt and Trudgian, The Riemann hypothesis is true up to 3*10^12,
https://doi.org/10.1112/blms.12460 .
Local recovered regression suite: 184 tests, 182 passes, 2 expected
legacy failures, 0 unexpected failures, observed elapsed 0.699 seconds.
No new Xi coefficient evaluation, Lean build, independent reviewer,
GRH extension, universal proof, gate approval or certified artifacts.
