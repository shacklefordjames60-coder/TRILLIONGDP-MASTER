# M0.180 — bounded reference completion

Creator / Originator: James Marcelle Shackelford | TrillionGDP. Project attribution only.
NOT_CERTIFIED. All gates closed. No production workloads or independent approval.

## Analytic tail bound (M0.176)
For the M0.173 kernel K_n, 0<K_n(u)<=32 n^4 exp(9u/2-3n^2 exp(2u)).
Using exp(2u)>=1+2u, e>2 and n^4<=16^(n-1), this is bounded by
32*16^(n-1)*2^(-3n^2)*exp(-u). The ratio of the n-dependent factors
at n+1 and n is 2^(1-6n). Sum the geometric majorant from n=N+1;
integrate u^(2k)exp(-u) over [0,infinity) to get the series error.
For u=U+v, U an integer 1..4, exp(2u)>=4^U(1+2v) and
exp(9U/2)<=3^(5U). Bound the n-sum by a geometric majorant with
first term 2^(-3*4^U) and ratio 16*2^(-9*4^U). The remaining
integral of (U+v)^(2k)exp(-(6*4^U-9/2)v) is a finite factorial sum.
Both errors may be added (overcounting their intersection is safe).
No actual Xi integral evaluated. Bounds require independent review.

## Analytic converse (M0.179; argument for review, not independent acceptance)
Let F(z)=prod_j(1+x_j z), with nonzero nodes counted with multiplicity,
sum_j |x_j|<infinity, and real Taylor coefficients. Define p_k=sum_j x_j^k
for k>=1 and m_k=p_(k+1) for k>=0. Then all x_j are positive real if
and only if the ordinary and shifted Hankel matrices of m are PSD at
EVERY dimension.
Forward: the finite positive measure sum_j x_j delta_(x_j) represents m.
Reverse: Stieltjes' theorem gives a positive measure mu on [0,infinity).
With R=sup_j |x_j|>0 and C=sum_j|x_j|, |m_k|<=C R^k. For any a>R,
mu([a,infinity)) <= C(R/a)^k, so mu is supported in [0,R].
The empty node case is immediate. Near z=0, equality of moments gives
F'(z)/F(z)=sum_j x_j/(1+x_j z)=integral (1+x z)^(-1) dmu(x).
The right-hand side is holomorphic on C minus (-infinity,-1/R].
By the meromorphic identity theorem F'/F has no poles in that domain.
But at each -1/x_j it has a nonzero residue equal to the multiplicity;
therefore -1/x_j lies on the excluded negative real ray and x_j>0.
The converse uses no RH premise and does not require Carleman.
For classical Xi, evenness, Xi(0)!=0, order one and paired Hadamard
factorization give F(z)=Xi(i sqrt(z))/Xi(0) with x_j=1/t_j^2.
Thus the all-order positivity condition is equivalent to classical RH,
not a proof that the condition holds. No extension to general L-functions
is claimed (family-specific functional equation and central zeros matter).
References: https://encyclopediaofmath.org/wiki/Riemann_xi-function ;
Schmuedgen, The Moment Problem, Springer 2017, Thm 3.12,
https://link.springer.com/book/10.1007/978-3-319-64546-9 .

## Release disposition
M0.177 interval LDL and explicit negative quadratic-form witness added.
M0.178 synthetic coefficient-to-moment integration added, including a
constant-kernel integral fixture with known entire function sinh(sqrt(z))/sqrt(z).
M0.180 bounded regression suite complete for this increment only.
Historical M0.158 unchanged; two legacy expected failures remain. Strict
replacement exists separately. No full M0.162 recovery, Lean build, actual
Xi coefficient workload, universal positivity proof, independent reviewer,
production authorization or certified artifacts. Certified count 0/17000000.
The synthetic pipeline accepts caller-supplied integrals and cannot validate
their origin. A conditional obstruction is not a counterexample to RH.
The next independent gate is G0; no local action can substitute for it.
