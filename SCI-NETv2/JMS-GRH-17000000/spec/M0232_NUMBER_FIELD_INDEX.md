# M0.232 — Number-field lattice indices and arithmetic volume
Creator / Originator: James Marcelle Shackelford | TrillionGDP (project attribution only).
NOT_CERTIFIED. Independent gates remain closed.

For full-rank O_K lattices L' subset L with finite quotient T, localize at each prime ideal P. The local DVR elementary divisors have lengths a_(P,i); their sum ell_P is the length of T_P. A composition series has residue-field factors of cardinality N(P). Primary decomposition yields [L:L']_Z=product_P N(P)^ell_P. For P over p, the rational valuation is sum_(P|p) f_P ell_P. For L'=p^k O_K^n, ell_P=e_P k n, so the index is p^(k n [K:Q]) by sum e_P f_P=[K:Q].

In normalized Minkowski coordinates (sqrt(2) scaling for each complex real/imaginary coordinate), covol(O_K)=sqrt(abs(discriminant K)). An integral ideal a has covol(a)=N(a)covol(O_K). Unscaled complex coordinates give the factor 2^(-r2). For any fixed positive definite metric on the common real space, det G_L'/det G_L=[L:L']_Z^2, so the log Gram correction equals 2 sum_P ell_P log N(P). This is a real Gram determinant over Z bases, not an arbitrary single-embedding Hermitian determinant.

For nonzero beta and alpha in O_K, the index of {x: alpha*x in (beta)} equals N((beta))/N((alpha,beta)), by the image-cokernel exact sequence. In an imaginary quadratic field Q(sqrt(-d)), d positive squarefree, use the integral basis 1,w, where w=(1+sqrt(-d))/2 if d=3 mod 4 and w=sqrt(-d) otherwise. If w^2-t*w+u=0, multiplication by a+b*w is [[a,-b*u],[b,a+b*t]]. Its determinant is the element norm. The sum-ideal norm is the gcd of the maximal minors of the two multiplication matrices concatenated. This works even for nonprincipal sum ideals. Prime splitting is obtained from the factorization of the integral-basis polynomial modulo p; the number of distinct roots distinguishes inert, ramified and split cases.

The product formula, with normalized finite valuations, reads sum_real log|sigma(alpha)|+2 sum_complex log|tau(alpha)|=sum_P v_P(alpha) log N(P) for alpha nonzero. It converts local divisibility to a global constraint, but does not establish the external theta-lift determinant bounds without the actual arithmetic premises.
Reference: https://openmaths.org/courses/NT-ANT/lattices-minkowskis-theorem-and-the-minkowski-embedding.html
Reference implementation limits: squarefree d<=4096, integer coordinates <=10^6 in absolute value, primes<=257, scalar k<=64 and rank<=32. No full arbitrary number-field implementation or extracted theta-lift lattice.
Observed baseline: 423 tests, 421 passes, two expected failures. Expanded: 431 tests, 429 passes, two expected failures, zero unexpected. Eight new bounded tests. No local Lean replay, production arithmetic workload, independent certification or certified artifacts.
